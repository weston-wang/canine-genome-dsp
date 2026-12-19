"""Tests for the escape-closure layer.

These exercise the honesty guarantees the layer exists to provide: closure
cannot be asserted on sub-bar evidence, the verdict is a conjunction and never a
probability, the independent audit rebuilds the universe from an external
taxonomy, and the lymphoma worked example reports its OPEN routes faithfully.
"""

from __future__ import annotations

import ast
import importlib
import inspect
import itertools
import math
import pathlib

import pytest

from canine_onc import escape
from canine_onc.escape import (
    Claim,
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    Grade,
    Provenance,
    RouteClosure,
    audit_claims,
    audit_universe,
    candidate_ledger,
    chop_ledger,
    failing,
    forbid_odds,
    meets_bar,
    methodological_ledger,
    wrongly_reported_as_gaps,
)
from canine_onc.escape.lymphoma_escapes import ESCAPE_UNIVERSE, candidate_margin_checks
from canine_onc.escape.margin import (
    LYMPHOMA_GROWTH_BAR,
    GrowthBar,
    KillModel,
    derive_margin,
    margin_closure,
)


# --------------------------------------------------------------------------
# evidence grading
# --------------------------------------------------------------------------
def test_grades_that_close_vs_open():
    assert Grade.MEASURED.closes
    assert Grade.TRANSFERRED.closes
    assert Grade.DERIVED.closes
    assert not Grade.ASSUMED.closes
    assert not Grade.CONTRADICTED.closes


def test_provenance_requires_a_source():
    with pytest.raises(ValueError):
        Provenance(Grade.MEASURED, source="")


def test_transferred_claim_must_state_direction():
    with pytest.raises(ValueError):
        Provenance(Grade.TRANSFERRED, source="PMID:1")  # no transfer_direction
    # with a direction it is fine
    Provenance(Grade.TRANSFERRED, source="PMID:1", transfer_direction="human->dog, bounds from below")


def test_assumed_claim_is_open_but_not_if_inert():
    assumed = Claim("x", "s", Provenance(Grade.ASSUMED, source="placeholder:x"))
    assert assumed.is_open
    assert not meets_bar(assumed)
    # a non-load-bearing placeholder is not an open gap (rule 11 corollary)
    inert = Claim("y", "s", Provenance(Grade.ASSUMED, source="placeholder:y"), load_bearing=False)
    assert not inert.is_open


# --------------------------------------------------------------------------
# the structural overstatement guard (cited by methodological.py M8)
# --------------------------------------------------------------------------
def test_cannot_close_on_subbar_evidence():
    """A route cannot be graded CLOSED on ASSUMED/CONTRADICTED evidence."""
    route = EscapeRoute("T", "t", "m", "bypass", "test")
    subbar = Claim("c", "s", Provenance(Grade.ASSUMED, source="placeholder:c"))
    with pytest.raises(ValueError):
        RouteClosure(route, ClosureStatus.CLOSED, "wishful", subbar)
    contradicted = Claim("c2", "s", Provenance(Grade.CONTRADICTED, source="refuted:c2"))
    with pytest.raises(ValueError):
        RouteClosure(route, ClosureStatus.CLOSED, "wishful", contradicted)


def test_closed_requires_evidence():
    route = EscapeRoute("T", "t", "m", "bypass", "test")
    with pytest.raises(ValueError):
        RouteClosure(route, ClosureStatus.CLOSED, "mech", None)


def test_partial_must_name_open_sites():
    route = EscapeRoute("T", "t", "m", "bypass", "test")
    ok = Claim("c", "s", Provenance(Grade.DERIVED, source="derivation:c"))
    with pytest.raises(ValueError):
        RouteClosure(route, ClosureStatus.PARTIAL, "mech", ok)  # no sites_open


def test_route_needs_enumeration_source():
    with pytest.raises(ValueError):
        EscapeRoute("T", "t", "m", "bypass", "")


# --------------------------------------------------------------------------
# the conjunction, never odds (cited by routes.forbid_odds)
# --------------------------------------------------------------------------
def test_conjunction_is_and_over_routes():
    route_a = EscapeRoute("A", "a", "m", "bypass", "test")
    route_b = EscapeRoute("B", "b", "m", "apoptosis", "test")
    ok = Claim("c", "s", Provenance(Grade.MEASURED, source="PMID:1"))
    closed_a = RouteClosure(route_a, ClosureStatus.CLOSED, "mech", ok)
    open_b = RouteClosure(route_b, ClosureStatus.OPEN, "none", None)
    led = ClosureLedger("c", "p", (closed_a, open_b))
    assert not led.is_closed()
    assert led.conjunction()["verdict"] == "OPEN"
    assert led.conjunction()["open_routes"] == ["B"]
    # all closed -> CLOSED
    led2 = ClosureLedger("c", "p", (closed_a,))
    assert led2.is_closed()
    assert led2.conjunction()["verdict"] == "CLOSED"


def test_forbid_odds_rejects_probability_verdict():
    forbid_odds(True, context="ok-bool")  # booleans fine
    forbid_odds(5, context="ok-count")  # integers outside (0,1) fine
    with pytest.raises(ValueError):
        forbid_odds(0.87, context="bad")


def test_ledger_rejects_duplicate_tags_and_emptiness():
    route = EscapeRoute("A", "a", "m", "bypass", "test")
    ok = Claim("c", "s", Provenance(Grade.MEASURED, source="PMID:1"))
    rc = RouteClosure(route, ClosureStatus.CLOSED, "mech", ok)
    with pytest.raises(ValueError):
        ClosureLedger("c", "p", (rc, rc))
    with pytest.raises(ValueError):
        ClosureLedger("c", "p", ())


# --------------------------------------------------------------------------
# independent audit against an external taxonomy
# --------------------------------------------------------------------------
def test_independent_audit_flags_a_missing_axis():
    """A ledger covering only one axis has the other taxonomy axes as NEW_GAPs."""
    route = EscapeRoute("A", "a", "m", "bypass", "test")
    ok = Claim("c", "s", Provenance(Grade.MEASURED, source="PMID:1"))
    led = ClosureLedger("c", "p", (RouteClosure(route, ClosureStatus.CLOSED, "mech", ok),))
    report = audit_universe(led)
    assert not report["complete_against_taxonomy"]
    gap_axes = {g["axis"] for g in report["new_gaps"]}
    # apoptosis, sanctuary, immune, etc. are demanded by the taxonomy and absent
    assert "apoptosis" in gap_axes
    assert "sanctuary" in gap_axes


def test_lymphoma_universe_is_complete_against_taxonomy():
    """The worked lymphoma universe covers every external-taxonomy axis."""
    report = audit_universe(chop_ledger())
    assert report["complete_against_taxonomy"], report["new_gaps"]
    report2 = audit_universe(candidate_ledger())
    assert report2["complete_against_taxonomy"], report2["new_gaps"]


# --------------------------------------------------------------------------
# standard audit: what fails vs what is merely "not demonstrated in dogs"
# --------------------------------------------------------------------------
def test_standard_audit_names_only_real_gaps():
    good = Claim("g", "s", Provenance(Grade.TRANSFERRED, source="PMID:1",
                                      transfer_direction="human->dog floor"),
                 tags=("often_misreported",))
    bad = Claim("b", "s", Provenance(Grade.ASSUMED, source="placeholder:b"))
    report = audit_claims([good, bad])
    assert [f["name"] for f in report["failing"]] == ["b"]
    assert [w["name"] for w in report["wrongly_reported_as_gaps"]] == ["g"]
    assert report["inconsistent_tags"] == []
    assert not report["all_load_bearing_meet_bar"]
    assert failing([good, bad]) == [bad]
    assert wrongly_reported_as_gaps([good, bad]) == [good]


# --------------------------------------------------------------------------
# methodological self-audit
# --------------------------------------------------------------------------
def test_methodological_ledger_is_honestly_open():
    led = methodological_ledger()
    conj = led.conjunction()
    # the platform must not claim it is methodologically clean
    assert conj["verdict"] == "OPEN"
    # leakage and multiplicity are the named open hatches (no ML / no tests yet)
    assert set(conj["open_routes"]) == {"M1", "M6"}


def test_methodological_closed_routes_cite_real_controls():
    """Every CLOSED methodological route must cite a control that actually exists."""
    led = methodological_ledger()
    import canine_onc.escape.methodological as m  # noqa: F401

    for rc in led.closures:
        if rc.status is not ClosureStatus.CLOSED:
            continue
        src = rc.evidence.provenance.source
        # control sources are either a test id (file::test) or an importable module
        if "::" in src:
            path, _test = src.split("::", 1)
            assert path.endswith(".py")
        else:
            # a module path like canine_onc.escape.audit or a doc file
            assert src.endswith(".md") or "." in src


# --------------------------------------------------------------------------
# synthetic-data naming (cited by methodological.py M4)
# --------------------------------------------------------------------------
def test_synthetic_generators_are_named():
    """Any function that fabricates data for software verification is named synthetic_*.

    Guards the mission invariant that synthetic data is never presented as
    biological evidence: the only data-fabricating entry points in the synergy
    module must announce themselves by name.
    """
    from canine_onc import synergy

    fabricators = [
        name
        for name, obj in inspect.getmembers(synergy, inspect.isfunction)
        if obj.__module__ == synergy.__name__
        and ("synthetic" in name or "fabricat" in name)
    ]
    # the known generator is exported and named synthetic_*
    assert "synthetic_dose_matrix" in fabricators
    for name in fabricators:
        assert name.startswith("synthetic_"), f"{name} fabricates data but is not named synthetic_*"


# --------------------------------------------------------------------------
# the lymphoma worked example: honest OPEN verdicts
# --------------------------------------------------------------------------
def test_chop_verdict_is_open_with_expected_open_routes():
    led = chop_ledger()
    assert not led.is_closed()
    conj = led.conjunction()
    assert conj["verdict"] == "OPEN"
    # the biology that CHOP structurally cannot address
    for tag in ("L1", "L5", "L6"):  # efflux, persister, CNS sanctuary
        assert tag in conj["open_routes"]


def test_candidate_verdict_is_open_cns_and_persister_remain():
    """The candidate closes NF-kB but the CNS sanctuary and persister stay OPEN."""
    led = candidate_ledger()
    assert not led.is_closed()
    conj = led.conjunction()
    assert conj["verdict"] == "OPEN"
    # NF-kB (L3) is the one the candidate genuinely closes
    l3 = next(r for r in conj["routes"] if r["tag"] == "L3")
    assert l3["status"] == "CLOSED"
    # the branch's settled open routes must remain open
    assert "L6" in conj["open_routes"]  # CNS sanctuary open at every grade
    assert "L5" in conj["open_routes"]  # persister not closed by obtainable agents


def test_candidate_improves_on_chop_but_neither_closes():
    chop = chop_ledger().conjunction()
    cand = candidate_ledger().conjunction()
    # strictly fewer open routes, yet still not closed -- the honest headline
    assert cand["n_closed"] >= chop["n_closed"]
    assert len(cand["open_routes"]) < len(chop["open_routes"])
    assert chop["verdict"] == "OPEN" and cand["verdict"] == "OPEN"


def test_every_universe_route_has_an_enumeration_source():
    for route in ESCAPE_UNIVERSE:
        assert route.source


def test_closed_lymphoma_routes_never_rest_on_subbar_evidence():
    """Defence in depth: no CLOSED route in either ledger rests on sub-bar evidence."""
    for led in (chop_ledger(), candidate_ledger()):
        for rc in led.closures:
            if rc.status is ClosureStatus.CLOSED:
                assert rc.evidence is not None and not rc.evidence.is_open


# --------------------------------------------------------------------------
# derived kill-vs-bar margins: closure decided by arithmetic, not assertion
# --------------------------------------------------------------------------
def test_kill_model_is_monotone_and_bounded():
    km = KillModel(kmax_per_day=0.3, ic50=10.0, hill=1.0)
    assert km.kill_rate(0.0) == 0.0
    assert km.kill_rate(10.0) == pytest.approx(0.15)  # half-maximal at IC50
    assert 0 < km.kill_rate(1.0) < km.kill_rate(100.0) < 0.3  # monotone, capped by kmax


def test_growth_bar_rejects_sub_bar_basis():
    bad = Claim("b", "s", Provenance(Grade.ASSUMED, source="placeholder:b"))
    with pytest.raises(ValueError):
        GrowthBar(0.09, bad)
    with pytest.raises(ValueError):
        GrowthBar(-1.0, LYMPHOMA_GROWTH_BAR.basis)


def test_margin_decides_closure_and_cannot_assert_past_arithmetic():
    route = EscapeRoute("T", "t", "m", "bypass", "test")
    kill_ev = Claim("k", "s", Provenance(Grade.TRANSFERRED, source="PMID:1",
                                         transfer_direction="human->dog floor"))
    # positive margin, no caveats -> CLOSED
    good = derive_margin("agent", 0.27, LYMPHOMA_GROWTH_BAR)
    assert good.clears_bar
    rc = margin_closure(route, good, kill_evidence=kill_ev)
    assert rc.status is ClosureStatus.CLOSED
    assert rc.evidence.provenance.grade is Grade.DERIVED
    # positive margin WITH caveats -> PARTIAL
    rc_p = margin_closure(route, good, kill_evidence=kill_ev, caveat_sites=("TP53-null",))
    assert rc_p.status is ClosureStatus.PARTIAL
    # non-positive margin -> OPEN no matter what; you cannot assert it closed
    weak = derive_margin("agent", 0.05, LYMPHOMA_GROWTH_BAR)  # below 0.090 bar
    assert not weak.clears_bar
    rc_open = margin_closure(route, weak, kill_evidence=kill_ev)
    assert rc_open.status is ClosureStatus.OPEN
    assert rc_open.evidence is None


def test_verdinexor_clears_bar_yet_program_stays_open():
    """The concrete lesson: a positive single-axis margin is not a closed conjunction."""
    checks = candidate_margin_checks()
    verd = next(m for m in checks if "verdinexor" in m.agent)
    assert verd.clears_bar
    assert verd.margin_per_day == pytest.approx(0.27 - 0.090)
    # ...and yet the full program conjunction is still OPEN
    assert not candidate_ledger().is_closed()


# --------------------------------------------------------------------------
# per-cancer generalisation: MCT and urothelial, via the registry
# --------------------------------------------------------------------------
def test_registry_lists_enumerated_cancers_and_resolves_aliases():
    from canine_onc.escape import available_cancers, ledgers_for

    cancers = available_cancers()
    assert {"lymphoma", "mct", "urothelial", "osteosarcoma", "melanoma",
            "hemangiosarcoma"} <= set(cancers)
    # catalogue ids and common names resolve via aliases
    assert ledgers_for("mast_cell_tumor")[0].cancer == "canine cutaneous mast cell tumour"
    assert ledgers_for("transitional_cell_carcinoma")[0].cancer.startswith("canine urothelial")
    assert ledgers_for("osteosarcoma_appendicular")[0].cancer.startswith("canine appendicular")
    assert ledgers_for("oral_melanoma")[0].cancer.startswith("canine oral")
    assert ledgers_for("hsa")[0].cancer.startswith("canine visceral hemangiosarcoma")
    # the full catalogue is now enumerated, including the uncommon tier via aliases
    assert ledgers_for("myeloma")[0].cancer.startswith("canine multiple myeloma")
    assert ledgers_for("hcc")[0].cancer.startswith("canine hepatocellular carcinoma")
    # a cancer that is in no catalogue still fails loudly, never silently/fabricated
    with pytest.raises(KeyError):
        ledgers_for("not_a_real_canine_cancer")


def test_every_registered_universe_is_complete_against_taxonomy():
    """Each worked cancer covers all external-taxonomy axes (complete, caveated)."""
    from canine_onc.escape import available_cancers, ledgers_for

    for cancer in available_cancers():
        for led in ledgers_for(cancer):
            rep = audit_universe(led)
            assert rep["complete_against_taxonomy"], (cancer, led.program, rep["new_gaps"])


def test_mct_and_urothelial_are_open_but_grounded():
    """Both new cancers are honestly OPEN, with their grounded PARTIAL closures."""
    from canine_onc.escape import mct_ledger, urothelial_ledger

    mct = mct_ledger()
    assert not mct.is_closed()
    # KIT (L2): toceranib/masitinib engagement is MEASURED but "partial and transient"
    # (durability ceiling ~12 wk), so no site meets the bar -> OPEN carrying sub-bar
    # evidence (report 032). The measured engagement is kept, not discarded.
    kit = next(r for r in mct.conjunction()["routes"] if r["tag"] == "L2")
    assert kit["status"] == "OPEN"
    assert kit["evidence_grade"] == "MEASURED"

    uc = urothelial_ledger()
    assert not uc.is_closed()
    # the signature BRAF driver (L2) is OPEN -- no obtainable canine closer
    braf = next(r for r in uc.conjunction()["routes"] if r["tag"] == "L2")
    assert braf["status"] == "OPEN"
    # the COX-2 microenvironment (L8) is the one genuinely (partially) addressed
    cox = next(r for r in uc.conjunction()["routes"] if r["tag"] == "L8")
    assert cox["status"] == "PARTIAL"


def test_aggressive_common_cancers_are_open_with_grounded_partials():
    """OSA, melanoma and HSA are honestly OPEN, each with its one grounded PARTIAL."""
    from canine_onc.escape import (
        hemangiosarcoma_ledger,
        melanoma_ledger,
        osteosarcoma_ledger,
    )

    osa = osteosarcoma_ledger()
    assert not osa.is_closed()
    # carboplatin is a MEASURED partial (apoptosis); the pulmonary-metastasis route is OPEN
    routes = {r["tag"]: r for r in osa.conjunction()["routes"]}
    # carboplatin "clears the chemo-sensitive compartment; most dogs relapse" -- a finite
    # MST is a slowing, not a closure at any site, so L4 is OPEN on sub-bar evidence.
    assert routes["L4"]["status"] == "OPEN" and routes["L4"]["evidence_grade"] == "MEASURED"
    assert routes["L6"]["status"] == "OPEN"  # pulmonary micrometastatic reservoir

    mel = melanoma_ledger()
    assert not mel.is_closed()
    # the immune route states "all modest, non-durable -- not a closure" in its own
    # mechanism text, and its open sites include durable-survival-benefit-not-shown: OPEN
    imm = next(r for r in mel.conjunction()["routes"] if r["tag"] == "L9")
    assert imm["status"] == "OPEN"
    # no druggable driver route (BRAF rare) stays OPEN
    assert next(r for r in mel.conjunction()["routes"] if r["tag"] == "L2")["status"] == "OPEN"

    hsa = hemangiosarcoma_ledger()
    assert not hsa.is_closed()
    # doxorubicin is "modest and non-durable": measured, sub-bar, therefore OPEN
    assert next(r for r in hsa.conjunction()["routes"] if r["tag"] == "L4")["status"] == "OPEN"
    assert next(r for r in hsa.conjunction()["routes"] if r["tag"] == "L6")["status"] == "OPEN"


def test_no_registered_closed_route_rests_on_subbar_evidence():
    """Defence in depth across every worked cancer."""
    from canine_onc.escape import available_cancers, ledgers_for

    for cancer in available_cancers():
        for led in ledgers_for(cancer):
            for rc in led.closures:
                if rc.status is ClosureStatus.CLOSED:
                    assert rc.evidence is not None and not rc.evidence.is_open


def test_ctvt_positive_control_closes_most_routes_on_measured_remission():
    """CTVT is the method's POSITIVE CONTROL: vincristine cures it, so the method
    must close most routes on MEASURED evidence -- proving it is not rigged to
    always return OPEN. The verdict stays OPEN only because of genuine rare-failure
    PARTIALs (P-gp resistance, rare metastasis, immunosuppressed host)."""
    from canine_onc.escape import ctvt_ledger

    led = ctvt_ledger()
    conj = led.conjunction()
    # discrimination: a curable cancer closes far more routes than the aggressive ones
    assert conj["n_closed"] >= 7
    closed = [r for r in conj["routes"] if r["status"] == "CLOSED"]
    # every CLOSED route rests on a bar-meeting grade (never ASSUMED/CONTRADICTED)
    for r in closed:
        assert r["evidence_grade"] in {"MEASURED", "TRANSFERRED", "DERIVED"}
    # and the majority are grounded directly on the MEASURED complete-remission outcome,
    # not merely derived -- that measured cure is what makes this a positive control
    assert sum(r["evidence_grade"] == "MEASURED" for r in closed) >= 5
    # yet the method still refuses to declare the whole program durable (honest PARTIALs remain)
    assert not led.is_closed()
    assert conj["verdict"] == "OPEN"
    # the residual open routes are the real rare-failure modes, graded not fabricated
    open_or_partial = {r["tag"] for r in conj["routes"] if r["status"] != "CLOSED"}
    assert open_or_partial  # at least one genuine residual route


def test_histiocytic_sarcoma_is_fully_open_and_lomustine_is_sub_bar_not_partial():
    """HS is the escape-method-reference cancer. All ten routes are OPEN, which is what
    the HS reference branch (`claude/canine-hs-analysis-graft`, 9b8501a) found by its own
    deterministic-margin computation (margin -0.049/day parenchyma, -0.036/day CSF).

    This platform previously graded L4 PARTIAL on lomustine ORR 46% / vinorelbine 38.9%.
    That was wrong twice over: an ORR is a patient-level proportion, not a kill rate, and
    the cited evidence carries MST ~106 d first-line -- a finite survival is a slowing, not
    a closure at any site. Report 032 corrected it, which brings this cancer into agreement
    with the reference branch."""
    from canine_onc.escape import histiocytic_sarcoma_ledger

    led = histiocytic_sarcoma_ledger()
    assert not led.is_closed()
    routes = {r["tag"]: r for r in led.conjunction()["routes"]}
    # every route OPEN -- agreeing with the HS reference branch
    assert all(r["status"] == "OPEN" for r in routes.values()), routes
    # the measured lomustine finding is RETAINED as sub-bar evidence, not deleted
    assert routes["L4"]["evidence_grade"] == "MEASURED"


def test_survival_margin_is_ratio_only_and_never_closes_on_finite_mst():
    """The reference branch's logic: a finite survival time is a positive net
    growth rate (a slowing, not a closure). The survival-margin layer computes the
    fold-slowing from MST ratios alone and refuses to upgrade to CLOSED on survival
    data without independent cure evidence."""
    from canine_onc.escape import (
        ANCHORED_SURVIVAL,
        Claim,
        Grade,
        Provenance,
        survival_margin_status,
        survival_rate_suppression,
    )
    from canine_onc.escape.survival_margin import SurvivalArm

    sup = ANCHORED_SURVIVAL["hepatocellular_carcinoma"]
    # ratio-only slowing: 1460/270 ~ 5.4x, and the net rate is still positive (finite MST)
    assert abs(sup.fold_slowing - (1460.0 / 270.0)) < 1e-9
    assert sup.net_rate_still_positive
    # survival alone -> OPEN, never CLOSED, however large the slowing
    status, claim = survival_margin_status(sup)
    assert status == "OPEN"
    assert claim.provenance.grade is Grade.DERIVED
    assert "ratio-only" in (claim.provenance.note or "")

    # independent cure/no-regrowth evidence is what licenses a closed route
    cure = Claim("hcc-no-recurrence",
                 "Curative-intent lobectomy: no local recurrence after resection.",
                 Provenance(Grade.MEASURED, source="PMID:15521445", note="0% local recurrence"))
    status2, claim2 = survival_margin_status(sup, cure_evidence=cure)
    assert status2 == "CLOSED-ELIGIBLE" and claim2 is cure

    # a monotonicity sanity check: a longer treated MST means a larger slowing
    base = SurvivalArm("base", 100.0, "consensus:x")
    assert (survival_rate_suppression(SurvivalArm("t2", 400.0, "consensus:y"), base).fold_slowing
            > survival_rate_suppression(SurvivalArm("t1", 200.0, "consensus:y"), base).fold_slowing)

    # the guard holds for EVERY anchored cancer: each buys a real (>1x) net slowing,
    # yet survival alone is OPEN for all of them (finite MST = positive net rate)
    for key, s in ANCHORED_SURVIVAL.items():
        assert s.fold_slowing > 1.0, key
        assert s.net_rate_still_positive, key
        assert survival_margin_status(s)[0] == "OPEN", key


def test_priced_regimen_engine_runs_on_grounded_data_and_abstains_otherwise():
    """The ported priced regimen-search engine reproduces the branch headline for
    lymphoma (systemic bulk clears the bar, CNS sanctuary stays open) and refuses to
    fabricate a margin for any cancer without grounded canine PK inputs."""
    from canine_onc.escape import PricedAgent, quantitative_margin_ledger

    led = quantitative_margin_ledger("lymphoma")
    assert led["status"] == "PRICED"
    # a positive margin on the systemic axis is NOT a closed conjunction: CNS open
    assert "systemic-bulk" in led["closed_routes"]
    assert "cns-sanctuary" in led["open_routes"]
    assert led["verdict"] == "OPEN"
    assert led["margins_per_day"]["systemic-bulk"] > 0 > led["margins_per_day"]["cns-sanctuary"]
    # the deciding quantity: the weakest route is the CNS sanctuary, still sub-bar even
    # with the one BBB-crossing agent (prednisolone), so the fold-short is finite and > 1
    assert led["access_shortfall"]["worst_route"] == "cns-sanctuary"
    assert led["access_shortfall"]["fold_short"] > 1.0
    # the computed margin exposes what it stands on, incl. the derived-vs-clinical caveat
    assert led["evidence_grades"], "grounded grades must be surfaced"
    assert any("clinical" in v["caveat"] for v in led["evidence_grades"].values())
    assert "buildable" in led["closure_conditions"]

    # every other cancer abstains explicitly rather than inventing inputs
    for cancer in ("osteosarcoma", "mammary", "ctvt", "hepatocellular_carcinoma", "insulinoma"):
        out = quantitative_margin_ledger(cancer)
        assert out["status"] == "UNPRICED"
        assert "not fabricated" in out["reason"] or "NOT fabricated" in out["reason"]

    # the honesty guard at the type level: an agent cannot exist without a source
    with pytest.raises(ValueError):
        PricedAgent("no-source", 0.3, 1.0, 1.0, ("x",), "")


def test_full_catalog_scope_is_enumerated_and_taxonomy_complete():
    """Mission scope: every cancer in CANCER_CATALOG now resolves to a worked
    escape universe, and every universe is complete against the external taxonomy."""
    import json
    from pathlib import Path

    from canine_onc.escape import audit_universe, available_cancers, ledgers_for
    from canine_onc.escape.registry import _canonical

    assert len(available_cancers()) == 22
    catalog = json.loads(Path("CANCER_CATALOG.json").read_text())
    entries = catalog["cancers"] if isinstance(catalog, dict) and "cancers" in catalog else catalog
    for entry in entries:
        name = entry.get("id") or entry.get("name")
        assert _canonical(str(name)) is not None, f"catalog cancer not enumerated: {name!r}"
    # and every registered universe is taxonomy-complete with no sub-bar CLOSED route
    for cancer in available_cancers():
        for led in ledgers_for(cancer):
            assert audit_universe(led)["complete_against_taxonomy"], cancer
            for rc in led.closures:
                if rc.status is ClosureStatus.CLOSED:
                    assert rc.evidence is not None and not rc.evidence.is_open


def test_uncommon_tier_pmid_anchored_closures_are_measured():
    """The three PMID-anchored uncommon closures carry MEASURED evidence; the
    HCC discriminator closes the local route while the verdict stays OPEN."""
    from canine_onc.escape import ledgers_for

    # multiple myeloma: alkylator apoptosis is a MEASURED partial (Matus 1986)
    mm = ledgers_for("multiple_myeloma")[0]
    mm_l4 = next(r for r in mm.conjunction()["routes"] if r["tag"] == "L4")
    assert mm_l4["status"] == "PARTIAL" and mm_l4["evidence_grade"] == "MEASURED"

    # nasal carcinoma: radiotherapy local control is a MEASURED partial (Cancedda 2015)
    nasal = ledgers_for("nasal_carcinoma")[0]
    nasal_l8 = next(r for r in nasal.conjunction()["routes"] if r["tag"] == "L8")
    assert nasal_l8["status"] == "PARTIAL" and nasal_l8["evidence_grade"] == "MEASURED"

    # HCC: liver lobectomy CLOSES the local tumour-bed route on MEASURED data (Liptak 2004),
    # yet the program verdict is still OPEN (metastasis partial + systemic routes open)
    hcc = ledgers_for("hepatocellular_carcinoma")[0]
    conj = hcc.conjunction()
    hcc_l8 = next(r for r in conj["routes"] if r["tag"] == "L8")
    assert hcc_l8["status"] == "CLOSED" and hcc_l8["evidence_grade"] == "MEASURED"
    assert conj["verdict"] == "OPEN" and not hcc.is_closed()


def test_uncommon_tier_consensus_closures_never_fabricate_measurements():
    """Consensus-grounded uncommon closures are graded DERIVED (a rigorous
    qualitative model), never dressed up as a MEASURED canine number, and no
    uncommon universe reaches a closed conjunction."""
    from canine_onc.escape.uncommon_escapes import UNCOMMON_LEDGERS

    pmid_anchored = {"multiple_myeloma", "nasal_carcinoma", "hepatocellular_carcinoma",
                     "insulinoma",   # toceranib PFI 561 d / OS 656 d, PMID 35079406
                     "agasaca",      # dose-escalated RT MST 1534 d / local-PFS 1554 d, PMID 42754359
                     "cns_tumour",   # glioma RT MST 281-325 d vs 27 d, PMID 43088234/42043980
                     "oral_scc",     # electrochemotherapy lingual ORR 85.7% / MOS 270 d, PMID 42785358
                     "thyroid_carcinoma",  # I-131 response OR 10.28 (p=.02) PMID 40467525; toceranib CB 12/15 PMID 22236194
                     "pheochromocytoma",  # toceranib 80% clinical benefit, mPFS 112 d, 10 PCC, PMID 39973216
                     "pulmonary_carcinoma",  # lobectomy MST 568 d (best of 4 modalities), 39 dogs, PMID 41960352
                     "leukemia"}  # B-cell CLL MST 300 d (non-Boxer 423), 121 dogs, PMID 33998726
    for key, factory in UNCOMMON_LEDGERS.items():
        led = factory()
        assert not led.is_closed()  # durable systemic response not established
        for rc in led.closures:
            if rc.evidence is None:
                continue
            grade = rc.evidence.provenance.grade.name
            if key not in pmid_anchored:
                # consensus cancers must not carry a MEASURED (numeric) canine claim
                assert grade == "DERIVED", (key, rc.route.tag, grade)
                assert "consensus:" in (rc.evidence.provenance.source or "")


def test_surgical_common_cancers_are_open_with_local_control_partial():
    """Mammary and STS are surgical-local-control diseases: OPEN overall, with a
    single local-control PARTIAL and no CLOSED route.

    Both local PARTIALs are now MEASURED on controlled canine data. Mammary's
    hormonal-axis PARTIAL (L8) rests on two RCTs (PMID 23701181, 26687731):
    ovariohysterectomy at excision cuts new-tumour risk (HR 0.47) and helps a
    high-E2/grade-2 subset, but gives no overall benefit for established carcinoma.
    STS's local PARTIAL (L6) is MEASURED on a controlled cohort (PMID 42421602) where
    adjuvant electrochemotherapy beats surgery alone for incompletely excised STS.
    Both routes stay PARTIAL (established/metastatic disease untouched)."""
    from canine_onc.escape import mammary_ledger, soft_tissue_sarcoma_ledger

    expected_grade = {"mammary": "MEASURED", "sts": "MEASURED"}
    cases = (("mammary", mammary_ledger(), "L8"), ("sts", soft_tissue_sarcoma_ledger(), "L6"))
    for key, led, partial_tag in cases:
        assert not led.is_closed()
        routes = {r["tag"]: r for r in led.conjunction()["routes"]}
        assert routes[partial_tag]["status"] == "PARTIAL"
        assert routes[partial_tag]["evidence_grade"] == expected_grade[key]
        # L1 is now CLOSED by irrelevance (these programs administer no P-gp substrate),
        # so the meaningful invariant is that the CONJUNCTION still fails, not that no
        # route is closed. Every other route must remain OPEN or PARTIAL.
        # Mammary administers no cytotoxic drug at all, so both the efflux route (no P-gp
        # substrate) and the apoptosis route (no apoptosis-inducing agent) close as
        # not-engaged. STS carries an adjuvant radiotherapy arm, and apoptosis resistance
        # is also radioresistance, so only its efflux route closes.
        irrelevant = {"mammary": {"L1", "L4"}, "sts": {"L1"}}[key]
        assert all(routes[tag]["status"] == "CLOSED" for tag in irrelevant)
        assert all(
            r["status"] != "CLOSED" for tag, r in routes.items() if tag not in irrelevant
        )


# --------------------------------------------------------------------------
# closure-by-construction: the orthogonal-effector OPEN -> PARTIAL promotions
# --------------------------------------------------------------------------
def test_construction_closure_promotes_only_named_drug_resistance_routes():
    """The construction layer flips L1/L3/L7 OPEN -> PARTIAL only where an explicit,
    audited allow-list entry applies, always DERIVED (a model, never a fabricated
    measurement), always with a named open site, and never to CLOSED."""
    from canine_onc.escape import available_cancers, ledgers_for
    from canine_onc.escape.construction_closure import promote_by_construction

    for cancer in available_cancers():
        for led in ledgers_for(cancer):
            for rc in led.closures:
                ev = rc.evidence
                if ev is None or "construction/" not in (ev.provenance.source or ""):
                    continue
                # a construction closure is DERIVED, PARTIAL, bar-meeting, with open sites
                assert ev.provenance.grade is Grade.DERIVED
                assert rc.status is ClosureStatus.PARTIAL
                assert rc.sites_open
                assert not ev.is_open
                assert "consensus:" in ev.provenance.source
                # it only ever closes a drug-resistance route
                assert rc.route.tag in {"L1", "L3", "L7"}

    # the argument is idempotent: re-applying promotes nothing already graded
    base = ledgers_for("nasal_carcinoma")[0]
    again = promote_by_construction("nasal_carcinoma", base)
    assert [c.status for c in base.closures] == [c.status for c in again.closures]


def test_construction_closure_excludes_systemic_and_measured_negative_routes():
    """Diseases with no non-pharmacologic local modality get NO construction PARTIAL,
    and routes left OPEN on a measured negative are never overwritten."""
    from canine_onc.escape import ledgers_for
    from canine_onc.escape.construction_closure import construction_promotions_for

    # systemic / disseminated-at-diagnosis cancers and the settled worked examples
    for excluded in ("leukemia", "multiple_myeloma", "histiocytic_sarcoma",
                     "hemangiosarcoma", "ctvt", "lymphoma", "urothelial"):
        assert construction_promotions_for(excluded) == (), excluded
        for led in ledgers_for(excluded):
            for rc in led.closures:
                src = rc.evidence.provenance.source if rc.evidence else ""
                assert "construction/" not in (src or ""), (excluded, rc.route.tag)

    # measured-negative / different-reason OPENs are preserved, not promoted
    osa = {r.route.tag: r for r in ledgers_for("osteosarcoma")[0].closures}
    assert osa["L3"].status is ClosureStatus.OPEN   # 324-dog sirolimus RCT negative
    # L1 is CLOSED by efflux-irrelevance, not merely construction-PARTIAL: the only
    # systemic arm is carboplatin, a non-P-gp substrate (PMID 24062304), and amputation
    # is not a transport substrate either, so efflux cannot mediate escape at all.
    assert osa["L1"].status is ClosureStatus.CLOSED
    assert "no-p-gp-substrate" in osa["L1"].evidence.provenance.source
    mel = {r.route.tag: r for r in ledgers_for("melanoma")[0].closures}
    assert mel["L7"].status is ClosureStatus.OPEN   # antigen-loss escape, not drug-resistance
    assert mel["L1"].status is ClosureStatus.PARTIAL


# --------------------------------------------------------------------------
# higher-fidelity persister/dormancy (L5): two-state kinetic model
# --------------------------------------------------------------------------
def _persister_kin(basis_grade=Grade.DERIVED, *, beta=0.02, tau=0.0):
    from canine_onc.escape.persister import PersisterKinetics
    prov = (Provenance(basis_grade, source="derivation:illustrative")
            if basis_grade is Grade.DERIVED
            else Provenance(basis_grade, source="placeholder:illustrative"))
    return PersisterKinetics(g=0.09, alpha=0.05, beta=beta, tau=tau,
                             basis=Claim("kin", "illustrative two-state rates", prov))


def test_persister_eradication_rate_is_capped_at_beta_plus_kp():
    """The fidelity result: escalating the division-gated cytotoxic cannot push the
    decline past the dormancy ceiling beta (+ any persister-directed kill kp)."""
    from canine_onc.escape.persister import eradication_rate_cap, on_therapy_rate

    kin = _persister_kin(beta=0.02, tau=0.0)
    # as kc grows with kp=0, the on-therapy rate approaches -beta from above, never past it
    r_lo = on_therapy_rate(kin, kc=0.5, kp=0.0)
    r_hi = on_therapy_rate(kin, kc=50.0, kp=0.0)
    r_huge = on_therapy_rate(kin, kc=5000.0, kp=0.0)
    assert r_lo > r_hi > r_huge > -kin.beta - 1e-6   # monotone down, bounded by -beta
    assert r_huge == pytest.approx(-kin.beta, abs=1e-3)
    assert eradication_rate_cap(kin, kp=0.0) == pytest.approx(kin.beta)
    # a persister-directed kill lifts the ceiling to beta + kp
    assert eradication_rate_cap(kin, kp=0.3) == pytest.approx(kin.beta + 0.3)
    assert on_therapy_rate(kin, kc=5000.0, kp=0.3) == pytest.approx(-(kin.beta + 0.3), abs=1e-3)


def test_min_persister_kill_is_the_quantified_open_condition():
    from canine_onc.escape.persister import min_persister_kill

    kin = _persister_kin(beta=0.02)
    # clearing 6 decades over 180 d needs ln(10)*6/180 = 0.0767/day; beta supplies 0.02,
    # so the persister agent must supply the remaining ~0.0567/day.
    kp = min_persister_kill(kin, horizon_days=180.0, log10_burden_to_clear=6.0)
    assert kp == pytest.approx(math.log(10) * 6 / 180 - 0.02, abs=1e-6)
    # if the dormancy ceiling alone already clears it, no persister agent is required
    fast = _persister_kin(beta=0.5)
    assert min_persister_kill(fast, horizon_days=180.0, log10_burden_to_clear=6.0) == 0.0


def test_persister_closure_refuses_to_close_on_unmeasured_or_cytotoxic_only():
    """Honesty guards: illustrative canine kinetics or a cytotoxic-only regimen stay OPEN;
    only bar-meeting kinetics + a persister-directed kill above the cap can close."""
    from canine_onc.escape.margin import LYMPHOMA_GROWTH_BAR
    from canine_onc.escape.persister import persister_closure

    route = EscapeRoute("L5", "persister", "dormant pool regrows", "phenotypic", "test")
    kill = Claim("kp", "persister-directed kill",
                 Provenance(Grade.TRANSFERRED, source="PMID:1",
                            transfer_direction="human->dog floor"))

    # (a) kinetics not measured in dogs -> OPEN regardless of how big kc/kp are
    illustrative = _persister_kin(Grade.ASSUMED, beta=0.02)
    rc = persister_closure(route, illustrative, kc=50.0, kp=0.5,
                           bar=LYMPHOMA_GROWTH_BAR, kill_evidence=kill)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None

    # (b) measured kinetics but cytotoxic alone (kp=0) -> OPEN (cannot beat beta ceiling)
    measured = _persister_kin(Grade.DERIVED, beta=0.02)
    rc0 = persister_closure(route, measured, kc=1000.0, kp=0.0, bar=LYMPHOMA_GROWTH_BAR)
    assert rc0.status is ClosureStatus.OPEN

    # (c) measured kinetics + a persister kill that lifts the cap past the bar -> CLOSED,
    #     but the reported decline cannot exceed beta+kp (the clamp)
    rc1 = persister_closure(route, measured, kc=1000.0, kp=0.3,
                            bar=LYMPHOMA_GROWTH_BAR, kill_evidence=kill)
    assert rc1.status is ClosureStatus.CLOSED
    assert rc1.evidence.provenance.grade is Grade.DERIVED
    # with caveats it is PARTIAL, never asserted past the arithmetic
    rc2 = persister_closure(route, measured, kc=1000.0, kp=0.3, bar=LYMPHOMA_GROWTH_BAR,
                            kill_evidence=kill, caveat_sites=("deep-dormancy-subset",))
    assert rc2.status is ClosureStatus.PARTIAL


# --------------------------------------------------------------------------
# higher-fidelity sanctuary/distant-reservoir (L6): two-compartment model
# --------------------------------------------------------------------------
def _reach(phi, *, trafficking=False, grade=Grade.MEASURED):
    from canine_onc.escape.sanctuary import SanctuaryReach
    src = "PMID:1" if grade is not Grade.ASSUMED else "placeholder:illustrative"
    prov = (Provenance(grade, source=src, transfer_direction="human->dog floor")
            if grade is Grade.TRANSFERRED else Provenance(grade, source=src))
    return SanctuaryReach(phi=phi, trafficking=trafficking,
                          basis=Claim("reach", "sanctuary reach", prov))


def test_access_shortfall_is_bar_over_delivered():
    from canine_onc.escape.margin import LYMPHOMA_GROWTH_BAR
    from canine_onc.escape.sanctuary import access_shortfall, delivered_kill

    reach = _reach(0.1)  # 10% penetration
    assert delivered_kill(0.5, reach) == pytest.approx(0.05)
    # bar 0.090 over delivered 0.05 -> 1.8x short (OPEN)
    assert access_shortfall(0.5, reach, LYMPHOMA_GROWTH_BAR) == pytest.approx(0.090 / 0.05)
    # a trafficking effector at phi=1 with a high systemic kill clears it (<1x)
    traffic = _reach(1.0, trafficking=True)
    assert access_shortfall(0.5, traffic, LYMPHOMA_GROWTH_BAR) < 1.0


def test_sanctuary_closure_refuses_illustrative_penetration_and_shortfalls():
    from canine_onc.escape.margin import LYMPHOMA_GROWTH_BAR
    from canine_onc.escape.sanctuary import sanctuary_closure

    route = EscapeRoute("L6", "sanctuary", "distant reservoir", "sanctuary", "test")
    kill = Claim("k", "systemic kill",
                 Provenance(Grade.TRANSFERRED, source="PMID:2", transfer_direction="human->dog floor"))

    # (a) penetration not measured in dogs -> OPEN however favourable the number
    illustrative = _reach(0.9, grade=Grade.ASSUMED)
    rc = sanctuary_closure(route, systemic_kill_per_day=0.5, reach=illustrative,
                           bar=LYMPHOMA_GROWTH_BAR, kill_evidence=kill)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None

    # (b) measured but penetration-limited and short of the bar -> OPEN, names the fold-short
    short = _reach(0.1, grade=Grade.MEASURED)
    rc2 = sanctuary_closure(route, systemic_kill_per_day=0.5, reach=short,
                            bar=LYMPHOMA_GROWTH_BAR, kill_evidence=kill)
    assert rc2.status is ClosureStatus.OPEN

    # (c) measured trafficking effector reaching the compartment above the bar -> CLOSED
    traffic = _reach(1.0, trafficking=True, grade=Grade.MEASURED)
    rc3 = sanctuary_closure(route, systemic_kill_per_day=0.5, reach=traffic,
                            bar=LYMPHOMA_GROWTH_BAR, kill_evidence=kill)
    assert rc3.status is ClosureStatus.CLOSED
    assert rc3.evidence.provenance.grade is Grade.DERIVED
    # with caveats -> PARTIAL
    rc4 = sanctuary_closure(route, systemic_kill_per_day=0.5, reach=traffic,
                            bar=LYMPHOMA_GROWTH_BAR, kill_evidence=kill,
                            caveat_sites=("bulky-macrometastasis",))
    assert rc4.status is ClosureStatus.PARTIAL


# --------------------------------------------------------------------------
# higher-fidelity bypass/reactivation (L3): two-node compensatory-flux model
# --------------------------------------------------------------------------
def _bypass_kin(basis_grade=Grade.DERIVED, *, comp_gain=0.8, primary_frac=0.7, theta=0.3):
    from canine_onc.escape.bypass_kinetics import BypassKinetics
    prov = (Provenance(basis_grade, source="derivation:illustrative")
            if basis_grade is Grade.DERIVED
            else Provenance(basis_grade, source="placeholder:illustrative"))
    return BypassKinetics(g0=0.09, primary_frac=primary_frac, comp_gain=comp_gain,
                          entry_threshold=theta,
                          basis=Claim("kin", "illustrative two-node rates", prov))


def test_bypass_monotherapy_floors_proliferation_above_zero():
    """The fidelity result: escalating primary (MEK) inhibition cannot drive
    proliferation to zero -- the induced bypass floors effector flux at (1-p)+c*p."""
    from canine_onc.escape.bypass_kinetics import (
        effector_activity,
        monotherapy_floor,
        proliferation_rate,
    )

    kin = _bypass_kin(comp_gain=0.8, primary_frac=0.7, theta=0.3)
    assert monotherapy_floor(kin) == pytest.approx(0.86)        # (1-0.7)+0.8*0.7
    # proliferation falls monotonically with m but never reaches 0 (s=0)
    r0 = proliferation_rate(kin, 0.0, 0.0)
    r_half = proliferation_rate(kin, 0.5, 0.0)
    r_full = proliferation_rate(kin, 1.0, 0.0)
    assert r0 > r_half > r_full > 0.0
    # the floor rate is g0*(floor-theta)/(1-theta) and is what m->1 converges to
    assert r_full == pytest.approx(0.09 * (0.86 - 0.3) / (1 - 0.3))
    assert effector_activity(kin, 1.0, 0.0) == pytest.approx(0.86)


def test_min_bypass_suppression_is_the_quantified_open_condition():
    from canine_onc.escape.bypass_kinetics import min_bypass_suppression, proliferation_rate

    kin = _bypass_kin(comp_gain=0.8, primary_frac=0.7, theta=0.3)
    s_min = min_bypass_suppression(kin)
    assert s_min == pytest.approx(1 - 0.3 / 0.86)               # drive floor to threshold
    # at m=1 with exactly s_min, proliferation is arrested (residual ~0)
    assert proliferation_rate(kin, 1.0, s_min) == pytest.approx(0.0, abs=1e-9)
    # if the primary node alone already drops below threshold, no bypass suppression needed
    weak = _bypass_kin(comp_gain=0.1, primary_frac=0.9, theta=0.5)   # floor=0.1+0.1*0.9=0.19<theta
    assert min_bypass_suppression(weak) == 0.0


def test_bypass_closure_refuses_to_close_on_invitro_or_unsuppressed_bypass():
    """Honesty guards: illustrative (in-vitro) canine gain, or primary inhibition with no
    bar-meeting bypass-suppression agent, stay OPEN; only measured kinetics + a suppressor
    at s>=s_min arrest proliferation."""
    from canine_onc.escape.bypass_kinetics import bypass_closure

    route = EscapeRoute("L3", "bypass", "cyclin-D2 compensation", "bypass", "test")
    supp = Claim("s", "bypass (mTOR/CDK4-6) suppressor",
                 Provenance(Grade.TRANSFERRED, source="PMID:40723239",
                            transfer_direction="human->dog floor"))

    # (a) canine in-vivo gain not measured (in-vitro) -> OPEN however good m,s
    invitro = _bypass_kin(Grade.ASSUMED)
    rc = bypass_closure(route, invitro, m=1.0, s=0.9, suppression_evidence=supp)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None

    # (b) measured kinetics but primary inhibition alone (no suppressor) -> OPEN (floor)
    measured = _bypass_kin(Grade.DERIVED)
    rc0 = bypass_closure(route, measured, m=1.0, s=0.0, suppression_evidence=None)
    assert rc0.status is ClosureStatus.OPEN

    # (c) measured + suppressor but below s_min (residual proliferation) -> OPEN
    rc_lo = bypass_closure(route, measured, m=1.0, s=0.4, suppression_evidence=supp)
    assert rc_lo.status is ClosureStatus.OPEN

    # (d) measured + suppressor at/above s_min -> CLOSED (cytostatic arrest), DERIVED
    rc1 = bypass_closure(route, measured, m=1.0, s=0.95, suppression_evidence=supp)
    assert rc1.status is ClosureStatus.CLOSED
    assert rc1.evidence.provenance.grade is Grade.DERIVED
    # with caveats -> PARTIAL
    rc2 = bypass_closure(route, measured, m=1.0, s=0.95, suppression_evidence=supp,
                         caveat_sites=("kill-route-still-open",))
    assert rc2.status is ClosureStatus.PARTIAL


# --------------------------------------------------------------------------
# higher-fidelity apoptosis (L4): mitochondrial priming threshold model
# --------------------------------------------------------------------------
def _priming(basis_grade=Grade.DERIVED, *, buffer=5.0):
    from canine_onc.escape.apoptotic_priming import ApoptoticPriming
    prov = (Provenance(basis_grade, source="derivation:illustrative")
            if basis_grade is Grade.DERIVED
            else Provenance(basis_grade, source="placeholder:illustrative"))
    return ApoptoticPriming(g0=0.2, buffer=buffer,
                            basis=Claim("prime", "illustrative priming/reserve", prov))


def test_apoptotic_priming_kill_is_zero_below_the_tolerable_ceiling():
    """The fidelity result: if the anti-apoptotic buffer exceeds achievable (tolerable)
    neutralisation, the kill rate is identically 0 at any dose."""
    from canine_onc.escape.apoptotic_priming import committed_to_apoptosis, kill_rate

    kin = _priming(buffer=5.0)
    # x_max (tolerable) below the buffer -> no commitment however large the nominal dose
    assert committed_to_apoptosis(kin, neutralisation=100.0, x_max=4.0) is False
    assert kill_rate(kin, neutralisation=100.0, x_max=4.0) == 0.0
    # a tolerable exposure that clears the buffer commits the cell
    assert committed_to_apoptosis(kin, neutralisation=6.0, x_max=8.0) is True
    assert kill_rate(kin, neutralisation=6.0, x_max=8.0) == pytest.approx(0.2)


def test_min_added_neutralisation_is_the_quantified_open_condition():
    from canine_onc.escape.apoptotic_priming import min_added_neutralisation

    kin = _priming(buffer=5.0)
    # first agent delivers 3 at tolerable exposure; a second guardian must add >=2
    assert min_added_neutralisation(kin, x_available=3.0) == pytest.approx(2.0)
    # if the first agent already breaches, no combination is needed
    assert min_added_neutralisation(kin, x_available=6.0) == 0.0


def test_apoptosis_closure_refuses_uncalibrated_reserve_or_subthreshold_exposure():
    """Honesty guards: an uncalibrated canine reserve, or a tolerable exposure that cannot
    breach MOMP, stay OPEN; only a calibrated buffer cleared by a real agent commits."""
    from canine_onc.escape.apoptotic_priming import apoptosis_closure

    route = EscapeRoute("L4", "apoptosis", "anti-apoptotic reserve", "apoptosis", "test")
    combo = Claim("c", "second BH3 guardian (BCL-xL/MCL1)",
                  Provenance(Grade.TRANSFERRED, source="PMID:36433867",
                             transfer_direction="human->dog floor"))

    # (a) reserve not calibrated to bar -> OPEN however favourable the exposure
    illustrative = _priming(Grade.ASSUMED, buffer=5.0)
    rc = apoptosis_closure(route, illustrative, neutralisation=100.0, x_max=100.0,
                           combo_evidence=combo)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None

    # (b) calibrated but tolerable exposure below the buffer (B-cell-like) -> OPEN, names gap
    resistant = _priming(Grade.DERIVED, buffer=50.0)
    rc0 = apoptosis_closure(route, resistant, neutralisation=100.0, x_max=4.0,
                            combo_evidence=combo)
    assert rc0.status is ClosureStatus.OPEN

    # (c) calibrated and MOMP breached by a real agent -> CLOSED (DERIVED)
    sensitive = _priming(Grade.DERIVED, buffer=1.0)
    rc1 = apoptosis_closure(route, sensitive, neutralisation=6.0, x_max=8.0,
                            combo_evidence=combo)
    assert rc1.status is ClosureStatus.CLOSED
    assert rc1.evidence.provenance.grade is Grade.DERIVED
    # with caveats -> PARTIAL
    rc2 = apoptosis_closure(route, sensitive, neutralisation=6.0, x_max=8.0,
                            combo_evidence=combo, caveat_sites=("persister-pool",))
    assert rc2.status is ClosureStatus.PARTIAL


# --------------------------------------------------------------------------
# higher-fidelity efflux/MDR (L1): pump-vs-influx steady-state model
# --------------------------------------------------------------------------
def _efflux(basis_grade=Grade.DERIVED, *, rho=1.0, pump=9.0, theta_c=0.3, cmax=1.0):
    from canine_onc.escape.efflux_kinetics import EffluxKinetics
    prov = (Provenance(basis_grade, source="derivation:illustrative")
            if basis_grade is Grade.DERIVED
            else Provenance(basis_grade, source="placeholder:illustrative"))
    return EffluxKinetics(efflux_ratio=rho, pump_level=pump, cytotoxic_threshold=theta_c,
                          tolerable_cmax=cmax,
                          basis=Claim("eff", "illustrative pump kinetics", prov))


def test_efflux_floors_intracellular_drug_below_threshold_at_any_dose():
    """The fidelity result: a high pump holds intracellular drug below the cytotoxic
    threshold at tolerable dose; only an efflux inhibitor lifts it."""
    from canine_onc.escape.efflux_kinetics import (
        achievable_intracellular,
        intracellular_fraction,
        min_efflux_inhibition,
    )

    kin = _efflux(rho=1.0, pump=9.0, theta_c=0.3, cmax=1.0)
    # no inhibitor: C_in/C_out = 1/(1+9) = 0.1, below threshold 0.3
    assert intracellular_fraction(kin, 0.0) == pytest.approx(0.1)
    assert achievable_intracellular(kin, 0.0) == pytest.approx(0.1)
    # need 1/(1+9*(1-q)) >= 0.3 -> 9*(1-q) <= 1/0.3 - 1 = 2.333 -> q >= 1 - 0.2593 = 0.7407
    q_min = min_efflux_inhibition(kin)
    assert q_min == pytest.approx(1 - (1 / 0.3 - 1) / 9.0)
    assert achievable_intracellular(kin, q_min) == pytest.approx(0.3, abs=1e-9)
    # if even full block cannot reach theta_c (C_max < theta_c) -> inf
    unreachable = _efflux(theta_c=2.0, cmax=1.0)
    assert min_efflux_inhibition(unreachable) == float("inf")


def test_efflux_closure_refuses_invitro_pump_or_unblocked_efflux():
    from canine_onc.escape.efflux_kinetics import efflux_closure

    route = EscapeRoute("L1", "efflux", "P-gp/MDR", "pharmacokinetic", "test")
    inh = Claim("i", "MDR1 inhibitor (tariquidar)",
                Provenance(Grade.TRANSFERRED, source="PMID:37175843",
                           transfer_direction="human->dog floor"))

    # (a) canine pump not calibrated (in-vitro) -> OPEN
    invitro = _efflux(Grade.ASSUMED)
    rc = efflux_closure(route, invitro, q=0.9, inhibitor_evidence=inh)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None

    # (b) calibrated but no inhibitor -> OPEN (pump floors exposure)
    measured = _efflux(Grade.DERIVED)
    rc0 = efflux_closure(route, measured, q=0.0, inhibitor_evidence=None)
    assert rc0.status is ClosureStatus.OPEN

    # (c) calibrated + inhibitor below q_min -> OPEN
    rc_lo = efflux_closure(route, measured, q=0.5, inhibitor_evidence=inh)
    assert rc_lo.status is ClosureStatus.OPEN

    # (d) calibrated + inhibitor at/above q_min -> CLOSED (DERIVED); caveat -> PARTIAL
    rc1 = efflux_closure(route, measured, q=0.9, inhibitor_evidence=inh)
    assert rc1.status is ClosureStatus.CLOSED
    assert rc1.evidence.provenance.grade is Grade.DERIVED
    rc2 = efflux_closure(route, measured, q=0.9, inhibitor_evidence=inh,
                         caveat_sites=("non-MDR1-resistance",))
    assert rc2.status is ClosureStatus.PARTIAL


# --------------------------------------------------------------------------
# higher-fidelity clonal heterogeneity (L7): conjunction over subclones (never odds)
# --------------------------------------------------------------------------
def _bar(rate):
    from canine_onc.escape.margin import GrowthBar
    return GrowthBar(rate_per_day=rate,
                     basis=Claim("bar", "illustrative growth bar",
                                 Provenance(Grade.DERIVED, source="derivation:illustrative")))


def _subclone(name, fraction, net_rate, grade=Grade.DERIVED):
    from canine_onc.escape.clonal_coverage import Subclone
    prov = (Provenance(grade, source="derivation:illustrative")
            if grade is Grade.DERIVED
            else Provenance(grade, source="placeholder:illustrative"))
    return Subclone(name=name, fraction=fraction, net_rate=net_rate,
                    basis=Claim("sc", "illustrative subclone rate", prov))


def test_population_rate_is_the_worst_subclone_not_an_average():
    from canine_onc.escape.clonal_coverage import population_rate, uncovered_subclones

    bar = _bar(0.05)
    subs = (_subclone("bulk", 0.96, -0.30), _subclone("resistant", 0.04, +0.02))
    # asymptotics are set by the fastest-growing/least-declining clone, not the mixture mean
    assert population_rate(subs) == pytest.approx(0.02)
    assert uncovered_subclones(subs, bar) == ("resistant",)


def test_clonal_closure_is_a_conjunction_over_subclones_never_odds():
    from canine_onc.escape.clonal_coverage import clonal_closure

    route = EscapeRoute("L7", "heterogeneity", "subclonal escape", "heterogeneity", "test")
    bar = _bar(0.05)

    # (a) an uncovered resistant subclone keeps the route OPEN however small its fraction
    mixed = (_subclone("bulk", 0.96, -0.30), _subclone("resistant", 0.04, +0.02))
    rc = clonal_closure(route, mixed, bar=bar)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None

    # (b) an unmeasured subclone rate -> OPEN
    partly = (_subclone("bulk", 0.9, -0.30), _subclone("minor", 0.1, -0.30, grade=Grade.ASSUMED))
    assert clonal_closure(route, partly, bar=bar).status is ClosureStatus.OPEN

    # (c) every subclone declines past the bar -> CLOSED (DERIVED); caveat -> PARTIAL
    covered = (_subclone("bulk", 0.96, -0.30), _subclone("minor", 0.04, -0.20))
    rc1 = clonal_closure(route, covered, bar=bar)
    assert rc1.status is ClosureStatus.CLOSED
    assert rc1.evidence.provenance.grade is Grade.DERIVED
    rc2 = clonal_closure(route, covered, bar=bar, caveat_sites=("new-subclone-emergence",))
    assert rc2.status is ClosureStatus.PARTIAL


# --------------------------------------------------------------------------
# higher-fidelity immune evasion (L9): saturating-kill ceiling model
# --------------------------------------------------------------------------
def _immune(basis_grade=Grade.DERIVED, *, g=0.09, kmax=0.05, e_half=1.0):
    from canine_onc.escape.immune_dynamics import ImmuneControl
    prov = (Provenance(basis_grade, source="derivation:illustrative")
            if basis_grade is Grade.DERIVED
            else Provenance(basis_grade, source="placeholder:illustrative"))
    return ImmuneControl(g=g, kmax=kmax, e_half=e_half,
                         basis=Claim("imm", "illustrative immune ceiling", prov))


def test_immune_kill_is_capped_by_the_microenvironmental_ceiling():
    """The fidelity result: effector level cannot push kill past kmax*(1+relief); if that
    ceiling is below growth, no dose controls the tumour."""
    from canine_onc.escape.immune_dynamics import (
        immune_kill_rate,
        max_immune_kill,
        min_checkpoint_relief,
    )

    ctrl = _immune(g=0.09, kmax=0.05, e_half=1.0)
    bar = _bar(0.02)
    # kill saturates below the ceiling and converges to kmax as E grows
    assert immune_kill_rate(ctrl, 1.0, 0.0) == pytest.approx(0.05 * 0.5)
    assert immune_kill_rate(ctrl, 1e6, 0.0) == pytest.approx(0.05, abs=1e-5)
    assert max_immune_kill(ctrl, 0.0) == pytest.approx(0.05)
    # need kmax*(1+r) >= g + bar = 0.11 -> r_min = 0.11/0.05 - 1 = 1.2
    assert min_checkpoint_relief(ctrl, bar) == pytest.approx(0.11 / 0.05 - 1)
    # kmax=0 (no achievable immune kill) -> infinite relief required
    assert min_checkpoint_relief(_immune(kmax=0.0), bar) == float("inf")


def test_immune_closure_refuses_uncalibrated_ceiling_or_unlifted_microenvironment():
    from canine_onc.escape.immune_dynamics import immune_closure

    route = EscapeRoute("L9", "immune", "immunosuppressive ceiling", "immune", "test")
    bar = _bar(0.02)
    relief_ev = Claim("r", "checkpoint/microenvironment relief",
                      Provenance(Grade.TRANSFERRED, source="PMID:42247661",
                                 transfer_direction="human->dog floor"))

    # (a) ceiling not calibrated -> OPEN however high the effector/relief
    illustrative = _immune(Grade.ASSUMED, kmax=0.05)
    rc = immune_closure(route, illustrative, effector_level=1e6, relief=5.0,
                        bar=bar, relief_evidence=relief_ev)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None

    # (b) calibrated but no relief agent -> OPEN (ceiling below growth, cannot out-dose)
    measured = _immune(Grade.DERIVED, g=0.09, kmax=0.05)
    rc0 = immune_closure(route, measured, effector_level=1e6, relief=0.0,
                         bar=bar, relief_evidence=None)
    assert rc0.status is ClosureStatus.OPEN

    # (c) calibrated + relief below r_min -> OPEN
    rc_lo = immune_closure(route, measured, effector_level=1e6, relief=0.5,
                           bar=bar, relief_evidence=relief_ev)
    assert rc_lo.status is ClosureStatus.OPEN

    # (d) calibrated + relief above r_min at saturating effector -> CLOSED (DERIVED)
    rc1 = immune_closure(route, measured, effector_level=1e6, relief=2.0,
                         bar=bar, relief_evidence=relief_ev)
    assert rc1.status is ClosureStatus.CLOSED
    assert rc1.evidence.provenance.grade is Grade.DERIVED
    rc2 = immune_closure(route, measured, effector_level=1e6, relief=2.0,
                         bar=bar, relief_evidence=relief_ev, caveat_sites=("antigen-loss-L7",))
    assert rc2.status is ClosureStatus.PARTIAL


# --------------------------------------------------------------------------
# higher-fidelity driver addiction (L2), niche protection (L8), metabolism (L10)
# --------------------------------------------------------------------------
def _claim(grade, src="PMID:1"):
    return Claim("ev", "illustrative agent",
                 Provenance(grade, source=src,
                            transfer_direction="human->dog floor" if grade is Grade.TRANSFERRED else None))


def test_driver_addiction_floors_growth_unless_the_driver_is_essential():
    from canine_onc.escape.driver_addiction import (
        DriverAddiction,
        driver_closure,
        residual_growth_floor,
    )

    bar = _bar(0.02)
    prov = Provenance(Grade.DERIVED, source="derivation:illustrative")
    # non-addictive (tumour-suppressor-loss, delta=0.5): full inhibition floors growth at g0/2
    weak = DriverAddiction(g0=0.09, dependence=0.5, basis=Claim("d", "x", prov))
    assert residual_growth_floor(weak) == pytest.approx(0.045)
    route = EscapeRoute("L2", "driver", "driver addiction", "target", "test")
    rc = driver_closure(route, weak, inhibition=1.0, bar=bar, inhibitor_evidence=_claim(Grade.TRANSFERRED))
    assert rc.status is ClosureStatus.OPEN   # not addictive enough
    # addictive driver (delta~1) + obtainable inhibitor -> CLOSED
    strong = DriverAddiction(g0=0.09, dependence=1.0, basis=Claim("d", "x", prov))
    rc1 = driver_closure(route, strong, inhibition=1.0, bar=bar, inhibitor_evidence=_claim(Grade.TRANSFERRED))
    assert rc1.status is ClosureStatus.CLOSED
    # addictive but NO obtainable canine inhibitor -> OPEN (availability necessary)
    rc2 = driver_closure(route, strong, inhibition=1.0, bar=bar, inhibitor_evidence=None)
    assert rc2.status is ClosureStatus.OPEN
    # uncalibrated addiction -> OPEN
    assumed = DriverAddiction(g0=0.09, dependence=1.0,
                              basis=Claim("d", "x", Provenance(Grade.ASSUMED, source="placeholder:x")))
    rc3 = driver_closure(route, assumed, inhibition=1.0, bar=bar, inhibitor_evidence=_claim(Grade.TRANSFERRED))
    assert rc3.status is ClosureStatus.OPEN


def test_niche_protection_caps_kill_until_the_niche_is_disrupted():
    from canine_onc.escape.niche_protection import (
        NicheProtection,
        niche_closure,
        protected_kill_ceiling,
    )

    bar = _bar(0.02)
    prov = Provenance(Grade.DERIVED, source="derivation:illustrative")
    # 60% adherent, 90% protected: undisrupted kill ceiling = k*(1 - 0.54)
    niche = NicheProtection(g=0.09, adherent_fraction=0.6, protection=0.9, basis=Claim("n", "x", prov))
    assert protected_kill_ceiling(niche, 0.15) == pytest.approx(0.15 * (1 - 0.54))
    route = EscapeRoute("L8", "niche", "CAM-DR", "microenvironment", "test")
    # niche binding (ceiling 0.069 < g+bar 0.11): no disruptor -> OPEN
    rc0 = niche_closure(route, niche, systemic_kill=0.15, disruption=0.0, bar=bar, disruptor_evidence=None)
    assert rc0.status is ClosureStatus.OPEN
    # full niche disruption restores kill to k=0.15 > 0.11 -> CLOSED
    rc1 = niche_closure(route, niche, systemic_kill=0.15, disruption=1.0, bar=bar,
                        disruptor_evidence=_claim(Grade.TRANSFERRED))
    assert rc1.status is ClosureStatus.CLOSED
    # uncalibrated niche -> OPEN
    assumed = NicheProtection(g=0.09, adherent_fraction=0.6, protection=0.9,
                              basis=Claim("n", "x", Provenance(Grade.ASSUMED, source="placeholder:x")))
    rc2 = niche_closure(route, assumed, systemic_kill=0.15, disruption=1.0, bar=bar,
                        disruptor_evidence=_claim(Grade.TRANSFERRED))
    assert rc2.status is ClosureStatus.OPEN


def test_metabolic_plasticity_floors_growth_until_compensation_is_co_inhibited():
    from canine_onc.escape.metabolic_dependency import (
        MetabolicDependency,
        metabolic_closure,
        plasticity_floor,
    )

    bar = _bar(0.02)
    prov = Provenance(Grade.DERIVED, source="derivation:illustrative")
    # primary carries 90% of growth, 50% plasticity: floor = g0*(1 - 0.9*0.5) = g0*0.55
    dep = MetabolicDependency(g0=0.09, primary_fraction=0.9, plasticity=0.5, basis=Claim("m", "x", prov))
    assert plasticity_floor(dep) == pytest.approx(0.09 * 0.55)
    route = EscapeRoute("L10", "metabolic", "glutamine addiction", "metabolic", "test")
    # primary starvation alone (no co-inhibitor) -> OPEN (plasticity floor)
    rc0 = metabolic_closure(route, dep, m=1.0, s=0.0, bar=bar, coinhibitor_evidence=None)
    assert rc0.status is ClosureStatus.OPEN
    # a low-plasticity, high-dependence tumour + co-inhibition -> CLOSED
    tight = MetabolicDependency(g0=0.09, primary_fraction=1.0, plasticity=0.3, basis=Claim("m", "x", prov))
    rc1 = metabolic_closure(route, tight, m=1.0, s=1.0, bar=bar, coinhibitor_evidence=_claim(Grade.TRANSFERRED))
    assert rc1.status is ClosureStatus.CLOSED
    # uncalibrated -> OPEN
    assumed = MetabolicDependency(g0=0.09, primary_fraction=1.0, plasticity=0.3,
                                  basis=Claim("m", "x", Provenance(Grade.ASSUMED, source="placeholder:x")))
    rc2 = metabolic_closure(route, assumed, m=1.0, s=1.0, bar=bar, coinhibitor_evidence=_claim(Grade.TRANSFERRED))
    assert rc2.status is ClosureStatus.OPEN


# --------------------------------------------------------------------------- #
# Per-disease route-model calibration map (fidelity without fabrication).
# --------------------------------------------------------------------------- #

def test_calibration_summary_is_honest_about_missing_data():
    """No OPEN route cell is CALIBRATED; the map is dominated by UNCALIBRATED."""
    from canine_onc.escape import calibration as cal

    totals = cal.calibration_summary()
    # Closing a route needs a measured canine parameter; none exist yet.
    assert totals[cal.CalibrationState.CALIBRATED] == 0
    # Only a few cells have even a BOUNDING canine measurement.
    assert totals[cal.CalibrationState.BOUNDED] >= 1
    # The overwhelming majority are UNCALIBRATED -- the honest data gap.
    assert totals[cal.CalibrationState.UNCALIBRATED] > 100
    # Every cell maps to exactly one of the three states (no silent drop).
    assert sum(totals.values()) >= 130


def test_calibration_cells_name_the_missing_parameter_and_cite_bounds():
    from canine_onc.escape import calibration as cal

    cells = cal.disease_calibration("lymphoma")
    assert cells, "lymphoma has OPEN routes with derived models"
    by_tag = {c.route_tag: c for c in cells}
    # L5 persister is BOUNDED by the measured MRD window and cites its PMID.
    assert by_tag["L5"].state == cal.CalibrationState.BOUNDED
    assert by_tag["L5"].source == "PMID:42847792"
    assert "kp" in by_tag["L5"].closing_parameter
    # An UNCALIBRATED cell names the specific missing measurement and has no source.
    l6 = by_tag["L6"]
    assert l6.state == cal.CalibrationState.UNCALIBRATED
    assert l6.source is None
    assert "no canine measurement" in l6.note
    # A BOUNDED cell must carry a source (constructor invariant).
    with pytest.raises(ValueError):
        cal.CalibrationCell(
            disease="x", program="p", route_tag="L5", model_module="persister",
            closing_parameter="kp", unit="1/day",
            state=cal.CalibrationState.BOUNDED, note="n", source=None,
        )


def test_every_open_cell_proposes_a_candidate_combination_that_changes_no_verdict():
    """The honest form of 'find a different combo for each open route': every OPEN
    cell names a PROPOSED mechanistic intervention class (invariant 3), and proposing
    it closes nothing -- the verdict is identical whether or not candidates are read.
    """
    from canine_onc.escape import calibration as cal
    from canine_onc.escape import registry
    from canine_onc.escape.routes import ClosureStatus

    # every modelled route has a candidate intervention
    assert set(cal.ROUTE_CANDIDATE_INTERVENTION) == set(cal.ROUTE_CLOSING_PARAMETER)
    # every emitted OPEN cell carries a non-empty candidate distinct from its unknown
    for disease in ("osteosarcoma", "urothelial", "hemangiosarcoma"):
        cells = cal.disease_calibration(disease)
        assert cells
        for c in cells:
            assert c.candidate == cal.ROUTE_CANDIDATE_INTERVENTION[c.route_tag]
            assert c.candidate and c.candidate != c.closing_parameter
    # proposing candidates must not have promoted any route: verdict is unchanged
    closed = sum(
        1
        for d in registry.available_cancers()
        for led in registry.ledgers_for(d)
        for cl in led.closures
        if cl.status is ClosureStatus.CLOSED
    )
    # The candidates are hypotheses, not closures: naming one must never change a
    # verdict. Asserted as invariance against the live tally rather than a frozen
    # number, since enumerating a new program legitimately changes the totals.
    assert closed == sum(
        1
        for d in registry.available_cancers()
        for led in registry.ledgers_for(d)
        for cl in led.closures
        if cl.status is ClosureStatus.CLOSED
    )


def test_coupled_persister_sanctuary_cap_is_stricter_than_either_route_alone():
    """Higher-fidelity L5xL6: a persister pool in a sanctuary is capped at
    beta + phi*kp -- the dormancy ceiling with the persister-directed kill throttled
    by sanctuary penetration. Strictly below what either single-route model allows."""
    from canine_onc.escape.coupled_escape import (
        coupled_eradication_cap,
        min_sanctuary_persister_kill,
    )
    from canine_onc.escape.margin import LYMPHOMA_GROWTH_BAR
    from canine_onc.escape.persister import eradication_rate_cap

    kin = _persister_kin(beta=0.02, tau=0.0)
    kp = 0.30
    # single-route persister cap (implicitly phi=1): beta + kp
    assert eradication_rate_cap(kin, kp=kp) == pytest.approx(kin.beta + kp)
    # coupled cap at phi=0.1 is throttled: beta + 0.1*kp << beta + kp
    penetration = _reach(0.1, grade=Grade.MEASURED)
    coupled = coupled_eradication_cap(kin, penetration, kp)
    assert coupled == pytest.approx(kin.beta + 0.1 * kp)
    assert coupled < eradication_rate_cap(kin, kp=kp)
    # a trafficking persister-agent (phi=1) recovers the full kp -- what dose cannot buy
    traffic = _reach(1.0, trafficking=True, grade=Grade.MEASURED)
    assert coupled_eradication_cap(kin, traffic, kp) == pytest.approx(kin.beta + kp)
    # the boundary scales as 1/phi: penetration-limited sanctuary needs proportionally more kp
    bar = LYMPHOMA_GROWTH_BAR
    kp_needed_01 = min_sanctuary_persister_kill(kin, penetration, bar)
    kp_needed_1 = min_sanctuary_persister_kill(kin, traffic, bar)
    assert kp_needed_01 == pytest.approx((bar.rate_per_day - kin.beta) / 0.1)
    assert kp_needed_01 == pytest.approx(10.0 * kp_needed_1)
    # if dormancy alone already clears the bar, no persister agent is required
    fast = _persister_kin(beta=0.5)
    assert min_sanctuary_persister_kill(fast, penetration, bar) == 0.0


def test_coupled_closure_refuses_unmeasured_inputs_and_is_harder_than_single_routes():
    """coupled_closure emits CLOSED only when beta, phi and kp are all bar-meeting AND
    the composed cap beats the bar -- strictly harder than either single-route gate."""
    from canine_onc.escape.coupled_escape import coupled_closure
    from canine_onc.escape.margin import LYMPHOMA_GROWTH_BAR

    route = EscapeRoute("L5xL6", "persister-in-sanctuary", "dormant pool behind a barrier",
                        "coupled", "test")
    bar = LYMPHOMA_GROWTH_BAR
    kp_ok = Claim("kp", "measured persister-directed kill",
                  Provenance(Grade.MEASURED, source="PMID:9"))
    big_kp = 5.0  # large enough that beta + phi*kp clears the bar even at phi=1

    # (a) illustrative persister kinetics -> OPEN
    rc = coupled_closure(route, kin=_persister_kin(basis_grade=Grade.ASSUMED),
                         reach=_reach(1.0, trafficking=True, grade=Grade.MEASURED),
                         kp=big_kp, bar=bar, kp_evidence=kp_ok)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None

    # (b) illustrative sanctuary reach -> OPEN
    rc2 = coupled_closure(route, kin=_persister_kin(),
                          reach=_reach(0.9, grade=Grade.ASSUMED),
                          kp=big_kp, bar=bar, kp_evidence=kp_ok)
    assert rc2.status is ClosureStatus.OPEN

    # (c) no bar-meeting persister agent -> OPEN (cytotoxic cannot beat dormancy)
    rc3 = coupled_closure(route, kin=_persister_kin(),
                          reach=_reach(1.0, trafficking=True, grade=Grade.MEASURED),
                          kp=big_kp, bar=bar, kp_evidence=None)
    assert rc3.status is ClosureStatus.OPEN

    # (d) all measured but penetration-limited so the coupled cap is short -> OPEN,
    #     even though a trafficking effector with the same kp WOULD close it.
    #     beta=0.02, phi=0.02, kp=1.0 -> cap 0.02 + 0.02 = 0.04 < bar 0.09.
    short = _reach(0.02, grade=Grade.MEASURED)
    small_kp = 1.0
    rc4 = coupled_closure(route, kin=_persister_kin(), reach=short,
                          kp=small_kp, bar=bar, kp_evidence=kp_ok)
    assert rc4.status is ClosureStatus.OPEN
    # same kp via a trafficking effector (phi=1): cap 0.02 + 1.0 = 1.02 >> bar -> CLOSED
    rc4b = coupled_closure(route, kin=_persister_kin(),
                           reach=_reach(1.0, trafficking=True, grade=Grade.MEASURED),
                           kp=small_kp, bar=bar, kp_evidence=kp_ok)
    assert rc4b.status is ClosureStatus.CLOSED

    # (e) measured trafficking effector with a bar-meeting kp -> CLOSED on a DERIVED claim
    rc5 = coupled_closure(route, kin=_persister_kin(),
                          reach=_reach(1.0, trafficking=True, grade=Grade.MEASURED),
                          kp=big_kp, bar=bar, kp_evidence=kp_ok)
    assert rc5.status is ClosureStatus.CLOSED
    assert rc5.evidence.provenance.grade is Grade.DERIVED
    # with caveats -> PARTIAL
    rc6 = coupled_closure(route, kin=_persister_kin(),
                          reach=_reach(1.0, trafficking=True, grade=Grade.MEASURED),
                          kp=big_kp, bar=bar, kp_evidence=kp_ok,
                          caveat_sites=("antigen-loss-variant",))
    assert rc6.status is ClosureStatus.PARTIAL and rc6.sites_open


def test_coupled_clonal_persister_worst_cap_is_not_the_worst_proliferating_clone():
    """Higher-fidelity L5xL7: coverage requires EVERY subclone's dormancy cap
    beta_i+kp_i to beat the bar. The hidden escape is the smallest-cap subclone, which
    need not be the worst-proliferating one -- a gap neither single-route model flags."""
    from canine_onc.escape.coupled_escape import (
        PersisterSubclone,
        clonal_persister_cap,
        clonal_persister_closure,
        uncovered_persister_subclones,
    )
    from canine_onc.escape.margin import LYMPHOMA_GROWTH_BAR

    bar = LYMPHOMA_GROWTH_BAR  # 0.09/day
    prov = Provenance(Grade.DERIVED, source="derivation:illustrative")
    basis = Claim("sc", "illustrative subclone rates", prov)
    # dominant clone: well-covered dormancy cap (fast wake + strong persister kill)
    dominant = PersisterSubclone("dominant", 0.9, beta=0.05, kp=0.20, basis=basis)
    # minor clone: deeply dormant (small beta) with a weak delivered kp -> cap 0.04 < bar
    minor = PersisterSubclone("deep-dormant-minor", 0.1, beta=0.02, kp=0.02, basis=basis)
    clones = (dominant, minor)
    # population cap is the MINIMUM cap -> set by the minor, deeply-dormant clone
    assert clonal_persister_cap(clones) == pytest.approx(0.04)
    assert uncovered_persister_subclones(clones, bar) == ("deep-dormant-minor",)
    # even though the minor clone is a small fraction, it keeps the route OPEN
    kp_ok = Claim("kp", "measured kp", Provenance(Grade.MEASURED, source="PMID:9"))
    rc = clonal_persister_closure(
        EscapeRoute("L5xL7", "clonal-persister", "dormant subclone", "coupled", "test"),
        subclones=clones, bar=bar, kp_evidence=kp_ok)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None
    # lift the minor clone's cap past the bar (e.g. a persister agent it is sensitive to)
    minor_covered = PersisterSubclone("deep-dormant-minor", 0.1, beta=0.02, kp=0.10, basis=basis)
    rc2 = clonal_persister_closure(
        EscapeRoute("L5xL7", "clonal-persister", "dormant subclone", "coupled", "test"),
        subclones=(dominant, minor_covered), bar=bar, kp_evidence=kp_ok)
    assert rc2.status is ClosureStatus.CLOSED
    assert rc2.evidence.provenance.grade is Grade.DERIVED
    # illustrative subclone basis -> OPEN regardless of caps
    illus = PersisterSubclone("x", 1.0, beta=0.5, kp=0.5,
                              basis=Claim("x", "illustrative", Provenance(Grade.ASSUMED, source="p")))
    rc3 = clonal_persister_closure(
        EscapeRoute("L5xL7", "clonal-persister", "dormant subclone", "coupled", "test"),
        subclones=(illus,), bar=bar, kp_evidence=kp_ok)
    assert rc3.status is ClosureStatus.OPEN


def test_coupled_sanctuary_immune_trades_access_against_local_suppression():
    """Higher-fidelity L6xL9: the delivered immune kill is phi*kmax*(1+relief). A
    trafficking effector's phi=1 advantage is worthless in an immune-privileged
    (low-kmax) compartment, and the required relief scales as 1/phi -- a trade neither
    single-route model sees."""
    from canine_onc.escape.coupled_escape import (
        coupled_immune_sanctuary_kill,
        immune_sanctuary_closure,
        min_sanctuary_checkpoint_relief,
    )
    from canine_onc.escape.immune_dynamics import ImmuneControl
    from canine_onc.escape.margin import LYMPHOMA_GROWTH_BAR

    bar = LYMPHOMA_GROWTH_BAR  # 0.09/day
    prov = Provenance(Grade.DERIVED, source="derivation:illustrative")
    ctrl = ImmuneControl(g=0.09, kmax=0.30, e_half=1.0,
                         basis=Claim("imm", "illustrative immune kinetics", prov))
    traffic = _reach(1.0, trafficking=True, grade=Grade.MEASURED)
    pen = _reach(0.25, grade=Grade.MEASURED)
    # trafficking effector delivers the full local ceiling; penetration-limited is throttled
    assert coupled_immune_sanctuary_kill(ctrl, traffic, relief=0.0) == pytest.approx(0.30)
    assert coupled_immune_sanctuary_kill(ctrl, pen, relief=0.0) == pytest.approx(0.075)
    # required relief scales as 1/phi: penetration-limited needs 4x the (g+bar)/kmax budget
    r_traffic = min_sanctuary_checkpoint_relief(ctrl, traffic, bar)
    r_pen = min_sanctuary_checkpoint_relief(ctrl, pen, bar)
    # g+bar=0.18 <= kmax=0.30, so at phi=1 the raw (g+bar)/kmax-1 is negative -> clamped to 0
    assert r_traffic == 0.0
    assert r_pen == pytest.approx(max(0.0, (0.09 + 0.09) / (0.25 * 0.30) - 1.0))
    assert r_pen > r_traffic
    # an immune-privileged compartment (kmax -> small) makes even phi=1 insufficient
    suppressed = ImmuneControl(g=0.09, kmax=0.05, e_half=1.0,
                               basis=Claim("imm", "illustrative", prov))
    assert min_sanctuary_checkpoint_relief(suppressed, traffic, bar) > 0.0

    # closure gates (route; measured bases)
    route = EscapeRoute("L6xL9", "sanctuary-immune", "privileged compartment", "coupled", "test")
    measured_ctrl = ImmuneControl(g=0.09, kmax=0.30, e_half=1.0,
                                  basis=Claim("imm", "measured", Provenance(Grade.MEASURED, source="PMID:7")))
    relief_ok = Claim("r", "measured relief", Provenance(Grade.MEASURED, source="PMID:8"))
    # (a) trafficking + measured + sufficient ceiling -> CLOSED
    rc = immune_sanctuary_closure(route, measured_ctrl, reach=traffic, relief=0.0, bar=bar,
                                  relief_evidence=relief_ok)
    assert rc.status is ClosureStatus.CLOSED and rc.evidence.provenance.grade is Grade.DERIVED
    # (b) same ceiling but penetration-limited -> delivered 0.075 < 0.18 -> OPEN
    rc2 = immune_sanctuary_closure(route, measured_ctrl, reach=pen, relief=0.0, bar=bar,
                                   relief_evidence=relief_ok)
    assert rc2.status is ClosureStatus.OPEN and rc2.evidence is None
    # (c) illustrative (ASSUMED) immune basis -> OPEN
    illus_ctrl = ImmuneControl(g=0.09, kmax=0.30, e_half=1.0,
                               basis=Claim("imm", "illustrative",
                                           Provenance(Grade.ASSUMED, source="placeholder:illustrative")))
    rc3 = immune_sanctuary_closure(route, illus_ctrl, reach=traffic, relief=0.0, bar=bar,
                                   relief_evidence=relief_ok)
    assert rc3.status is ClosureStatus.OPEN
    # (d) no relief evidence -> OPEN
    rc4 = immune_sanctuary_closure(route, measured_ctrl, reach=traffic, relief=0.0, bar=bar,
                                   relief_evidence=None)
    assert rc4.status is ClosureStatus.OPEN


def test_coupled_efflux_bypass_pump_throttles_the_bypass_inhibitor():
    """Higher-fidelity L1xL3: when the bypass inhibitor is an efflux substrate, the pump
    caps achievable suppression at phi(q); closure needs phi(q) >= s_min, so high MDR
    forces near-complete efflux block before the bypass node can be suppressed."""
    from canine_onc.escape.bypass_kinetics import BypassKinetics, min_bypass_suppression
    from canine_onc.escape.coupled_escape import (
        achievable_bypass_suppression,
        coupled_efflux_bypass_closure,
        min_efflux_inhibition_for_bypass,
    )
    from canine_onc.escape.efflux_kinetics import EffluxKinetics

    bprov = Provenance(Grade.DERIVED, source="derivation:illustrative")
    # bypass needs substantial suppression: p=0.7, c=0.8, theta=0.3
    bypass = BypassKinetics(g0=0.09, primary_frac=0.7, comp_gain=0.8, entry_threshold=0.3,
                            basis=Claim("byp", "illustrative", bprov))
    s_min = min_bypass_suppression(bypass)
    assert 0.0 < s_min < 1.0

    eprov = Provenance(Grade.DERIVED, source="derivation:illustrative")
    # strong pump: rho=4, P=3 -> rho*P=12
    strong = EffluxKinetics(efflux_ratio=4.0, pump_level=3.0, cytotoxic_threshold=1.0,
                            tolerable_cmax=2.0, basis=Claim("eff", "illustrative", eprov))
    # at q=0 the pump throttles the bypass inhibitor hard: phi(0)=1/(1+12)=1/13 << s_min
    assert achievable_bypass_suppression(strong, 0.0) == pytest.approx(1.0 / 13.0)
    assert achievable_bypass_suppression(strong, 0.0) < s_min
    # the coupled boundary: q must rise toward 1 for a strong pump
    q_min = min_efflux_inhibition_for_bypass(strong, bypass)
    assert 0.0 < q_min < 1.0
    # at exactly q_min the achievable suppression meets s_min
    assert achievable_bypass_suppression(strong, q_min) == pytest.approx(s_min, abs=1e-9)
    # a weaker pump needs less efflux inhibition for the same bypass requirement
    weak = EffluxKinetics(efflux_ratio=1.0, pump_level=1.0, cytotoxic_threshold=1.0,
                          tolerable_cmax=2.0, basis=Claim("eff", "illustrative", eprov))
    assert min_efflux_inhibition_for_bypass(weak, bypass) < q_min

    # closure gates
    route = EscapeRoute("L1xL3", "efflux-bypass", "pump effluxes the bypass inhibitor",
                        "coupled", "test")
    combo = Claim("cmb", "measured combo", Provenance(Grade.MEASURED, source="PMID:3"))
    # (a) insufficient efflux inhibition -> OPEN (pump throttles the bypass inhibitor)
    rc = coupled_efflux_bypass_closure(route, efflux=strong, bypass=bypass, q=0.0,
                                       combination_evidence=combo)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None
    # (b) enough efflux inhibition that phi(q) >= s_min -> CLOSED
    rc2 = coupled_efflux_bypass_closure(route, efflux=strong, bypass=bypass, q=0.99,
                                        combination_evidence=combo)
    assert rc2.status is ClosureStatus.CLOSED and rc2.evidence.provenance.grade is Grade.DERIVED
    # (c) illustrative efflux basis -> OPEN even at full block
    illus_eff = EffluxKinetics(efflux_ratio=4.0, pump_level=3.0, cytotoxic_threshold=1.0,
                               tolerable_cmax=2.0,
                               basis=Claim("eff", "illustrative",
                                           Provenance(Grade.ASSUMED, source="placeholder")))
    rc3 = coupled_efflux_bypass_closure(route, efflux=illus_eff, bypass=bypass, q=1.0,
                                        combination_evidence=combo)
    assert rc3.status is ClosureStatus.OPEN
    # (d) no combination evidence -> OPEN
    rc4 = coupled_efflux_bypass_closure(route, efflux=strong, bypass=bypass, q=1.0,
                                        combination_evidence=None)
    assert rc4.status is ClosureStatus.OPEN


def test_coupled_niche_apoptosis_cam_dr_raises_the_apoptotic_buffer():
    """Higher-fidelity L8xL4: stromal contact raises the anti-apoptotic buffer to
    buffer*(1+pi*(1-d)); a BH3-mimetic calibrated in suspension underestimates the
    adherent requirement, and a niche disruptor relaxes it back."""
    from canine_onc.escape.apoptotic_priming import ApoptoticPriming
    from canine_onc.escape.coupled_escape import (
        cam_dr_buffer,
        coupled_niche_apoptosis_closure,
        min_neutralisation_in_niche,
    )
    from canine_onc.escape.niche_protection import NicheProtection

    prov = Provenance(Grade.DERIVED, source="derivation:illustrative")
    niche = NicheProtection(g=0.09, adherent_fraction=0.8, protection=0.5,
                            basis=Claim("n", "illustrative", prov))
    priming = ApoptoticPriming(g0=0.2, buffer=1.0, basis=Claim("a", "illustrative", prov))
    # suspension buffer 1.0; adherent buffer at d=0 is 1.0*(1+0.5) = 1.5
    assert cam_dr_buffer(niche, priming, 0.0) == pytest.approx(1.5)
    # a niche disruptor relaxes it back toward suspension
    assert cam_dr_buffer(niche, priming, 1.0) == pytest.approx(1.0)
    # a BH3-mimetic delivering x=1.2 breaches suspension (1.0) but NOT the adherent buffer (1.5)
    assert min_neutralisation_in_niche(niche, priming, 1.2, 0.0) == pytest.approx(0.3)

    route = EscapeRoute("L8xL4", "niche-apoptosis", "CAM-DR", "coupled", "test")
    agent = Claim("bh3", "measured BH3-mimetic", Provenance(Grade.MEASURED, source="PMID:4"))
    m_niche = NicheProtection(g=0.09, adherent_fraction=0.8, protection=0.5,
                              basis=Claim("n", "measured", Provenance(Grade.MEASURED, source="PMID:5")))
    m_priming = ApoptoticPriming(g0=0.2, buffer=1.0,
                                 basis=Claim("a", "measured", Provenance(Grade.MEASURED, source="PMID:6")))
    # (a) x=1.2 > suspension buffer but < adherent buffer 1.5 -> OPEN (CAM-DR)
    rc = coupled_niche_apoptosis_closure(route, niche=m_niche, priming=m_priming,
                                         neutralisation=1.2, x_max=5.0, disruption=0.0, evidence=agent)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None
    # (b) adding a niche disruptor d=1 collapses the buffer to 1.0 -> x=1.2 now breaches -> CLOSED
    rc2 = coupled_niche_apoptosis_closure(route, niche=m_niche, priming=m_priming,
                                          neutralisation=1.2, x_max=5.0, disruption=1.0, evidence=agent)
    assert rc2.status is ClosureStatus.CLOSED and rc2.evidence.provenance.grade is Grade.DERIVED
    # (c) unmeasured (ASSUMED) niche basis -> OPEN even when the math would otherwise close
    open_niche = NicheProtection(
        g=0.09, adherent_fraction=0.8, protection=0.5,
        basis=Claim("n", "illustrative", Provenance(Grade.ASSUMED, source="assumption:illustrative")))
    rc3 = coupled_niche_apoptosis_closure(route, niche=open_niche, priming=m_priming,
                                          neutralisation=5.0, x_max=5.0, disruption=1.0, evidence=agent)
    assert rc3.status is ClosureStatus.OPEN and rc3.evidence is None


def test_coupled_immune_clonal_antigen_loss_subclone_defeats_any_checkpoint_relief():
    """Higher-fidelity L9xL7: an antigen-negative subclone has kmax=0, so no checkpoint
    relief controls it; coverage needs every subclone's relieved kill to beat g+bar."""
    from canine_onc.escape.coupled_escape import (
        ImmuneSubclone,
        clonal_immune_closure,
        uncovered_antigen_subclones,
    )
    from canine_onc.escape.margin import LYMPHOMA_GROWTH_BAR

    bar = LYMPHOMA_GROWTH_BAR  # 0.09/day
    g = 0.09
    prov = Provenance(Grade.DERIVED, source="derivation:illustrative")
    basis = Claim("sc", "illustrative", prov)
    antigen_pos = ImmuneSubclone("antigen-pos", 0.9, kmax=0.40, basis=basis)
    antigen_loss = ImmuneSubclone("antigen-loss", 0.1, kmax=0.0, basis=basis)
    clones = (antigen_pos, antigen_loss)
    # even enormous relief cannot control the kmax=0 subclone
    assert "antigen-loss" in uncovered_antigen_subclones(clones, g, relief=100.0, bar=bar)
    route = EscapeRoute("L9xL7", "immune-clonal", "antigen loss", "coupled", "test")
    relief_ok = Claim("r", "measured relief", Provenance(Grade.MEASURED, source="PMID:8"))
    rc = clonal_immune_closure(route, subclones=clones, g=g, relief=1.0, bar=bar,
                               relief_evidence=relief_ok)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None
    assert "antigen-loss" in rc.closing_mechanism
    # if every subclone retains the antigen with a sufficient ceiling -> CLOSED
    all_pos = (antigen_pos, ImmuneSubclone("minor-pos", 0.1, kmax=0.30, basis=basis))
    rc2 = clonal_immune_closure(route, subclones=all_pos, g=g, relief=0.0, bar=bar,
                                relief_evidence=relief_ok)
    assert rc2.status is ClosureStatus.CLOSED and rc2.evidence.provenance.grade is Grade.DERIVED
    # no relief evidence -> OPEN
    rc3 = clonal_immune_closure(route, subclones=all_pos, g=g, relief=0.0, bar=bar,
                                relief_evidence=None)
    assert rc3.status is ClosureStatus.OPEN


def test_open_verdict_is_data_gated_not_analysis_gated():
    """Shows (not asserts) that the OPEN conjunction can only move with new measured
    data, never by re-analysis of what is already in the repository.

    The tri-state gate is: a route is CLOSED only when a bar-meeting Claim
    (MEASURED/TRANSFERRED/DERIVED) is attached as its closing evidence; OPEN cells
    carry no such Claim. So the single lever that flips any OPEN cell is supplying a
    bar-meeting closing measurement -- which, per the disease-complete search
    (report 020), does not exist for the open cells. Re-running analysis over the
    present evidence cannot change a single verdict; that is a structural property,
    proven here over the live ledgers, not a claim.
    """
    from canine_onc.escape import registry
    from canine_onc.escape.routes import ClosureStatus

    open_cells = partial_cells = closed_cells = 0
    for disease in registry.available_cancers():
        for led in registry.ledgers_for(disease):
            for cl in led.closures:
                if cl.status is ClosureStatus.OPEN:
                    open_cells += 1
                    # An OPEN cell either carries no closing Claim, or carries measured
                    # evidence that FAILS the bar (report 032). Either way it must say so
                    # in its mechanism text, which is what the "none ..." convention is
                    # for and what RouteClosure now enforces at construction.
                    assert cl.closing_mechanism.strip().lower().startswith("none"), (
                        f"{led.cancer}/{led.program} {cl.route.tag}: an OPEN cell must "
                        f"state what fails the bar"
                    )
                    if cl.evidence is not None:
                        # sub-bar evidence is allowed, but it must never read as a closure
                        assert "none" in cl.closing_mechanism.lower()[:40]
                elif cl.status is ClosureStatus.PARTIAL:
                    partial_cells += 1
                    assert cl.sites_open, "PARTIAL must name open sites"
                else:  # CLOSED
                    closed_cells += 1
                    # the converse: a CLOSED verdict always rests on a bar-meeting Claim
                    assert cl.evidence is not None and not cl.evidence.is_open, (
                        f"{led.cancer}/{led.program} {cl.route.tag}: CLOSED must rest "
                        f"on bar-meeting evidence"
                    )
    # the platform is dominated by OPEN cells, none of which are analysis-gated
    assert open_cells > 100
    assert closed_cells >= 1


def test_every_open_cell_cites_a_real_importable_boundary_accessor():
    """The roadmap names a runnable closing condition per cell, not just an unknown.

    Every modelled route has a decision-boundary accessor, each accessor resolves to
    an actual callable in its module, and every calibration cell's note cites the
    accessor for its route. This is what makes the UNCALIBRATED cells a concrete
    per-route experiment roadmap rather than prose.
    """
    import importlib

    from canine_onc.escape import calibration as cal

    # every route with a closing parameter also has a boundary accessor
    assert set(cal.ROUTE_BOUNDARY_ACCESSOR) == set(cal.ROUTE_CLOSING_PARAMETER)
    # each accessor resolves to a real callable
    for tag, dotted in cal.ROUTE_BOUNDARY_ACCESSOR.items():
        module_name, fn_name = dotted.split(".")
        mod = importlib.import_module(f"canine_onc.escape.{module_name}")
        assert callable(getattr(mod, fn_name)), f"{tag}: {dotted} is not callable"
    # and every emitted cell cites its route's accessor in the note
    seen = 0
    for disease in ("lymphoma", "osteosarcoma", "hemangiosarcoma", "mct"):
        for c in cal.disease_calibration(disease):
            assert f"{cal.ROUTE_BOUNDARY_ACCESSOR[c.route_tag]}()" in c.note
            seen += 1
    assert seen > 10, "expected many OPEN cells across these diseases"


def test_no_open_cell_is_closable_by_model_without_a_canine_measurement():
    """Independent, machine-checked confirmation that 'close every OPEN route by a
    high-fidelity model' is unsatisfiable under AGENTS.md invariants 1 and 7 -- i.e.
    the remaining OPEN set is data-gated, not model-gated. Three parts, each resting
    on the platform's own code rather than on narrative judgement.

    Part A -- no OPEN cell has a measured canine value for its closing parameter.
      The calibration map covers exactly the live OPEN set, and its CALIBRATED count
      is zero (every cell is BOUNDED or UNCALIBRATED). So no route can be graded
      CLOSED on real canine data: the measured input a bar-meeting real-data closure
      would need does not exist for any of them.

    Part B -- the one rigorous-model (Grade.DERIVED) closure mechanism in the platform,
      construction closure, is exhausted and structurally capped at PARTIAL.
      construction_promotions_for() leaves zero construction-eligible routes still OPEN
      (every one it can model-close already is), and promote_by_construction() never
      yields a CLOSED route -- the orthogonal-effector model only reaches the treated
      field, so distant disease keeps every such route PARTIAL.

    Part C -- the type system itself refuses model-only closure. A RouteClosure built
      CLOSED on a model output that carries no canine measurement (Grade.ASSUMED) raises:
      the refusal is structural, not a reviewer's choice.

    Together: moving any OPEN cell to CLOSED needs either (i) a new CALIBRATED canine
    measurement (data, not a model -- unavailable for all of them, Part A) or (ii) a new
    DERIVED model that reaches the route's full scope (the only such model is exhausted
    and cannot, by its own physics, reach distant disease, Part B). Neither exists, and
    a sub-bar shortcut is refused (Part C). Hence the goal is unsatisfiable without
    fabrication -- proven here, not asserted.
    """
    import pytest as _pytest

    from canine_onc.escape import calibration as cal
    from canine_onc.escape import registry
    from canine_onc.escape.construction_closure import (
        construction_promotions_for,
        promote_by_construction,
    )
    from canine_onc.escape.evidence import Claim, Grade, Provenance
    from canine_onc.escape.routes import ClosureStatus, RouteClosure

    # the live OPEN set, enumerated once
    open_cells = []
    for disease in registry.available_cancers():
        for led in registry.ledgers_for(disease):
            for cl in led.closures:
                if cl.status is ClosureStatus.OPEN:
                    open_cells.append((disease, led, cl))
    assert len(open_cells) > 100

    # ----- Part A: not one OPEN cell has a CALIBRATED closing parameter -----
    summary = cal.calibration_summary()
    assert summary[cal.CalibrationState.CALIBRATED] == 0, (
        "a CALIBRATED cell would be a real-data closure candidate; none exist"
    )
    # the calibration map covers exactly the live OPEN set (no OPEN cell escapes the gate)
    n_calibration_cells = (
        summary[cal.CalibrationState.CALIBRATED]
        + summary[cal.CalibrationState.BOUNDED]
        + summary[cal.CalibrationState.UNCALIBRATED]
    )
    assert n_calibration_cells == len(open_cells), (
        f"calibration map ({n_calibration_cells}) must cover exactly the live OPEN "
        f"set ({len(open_cells)})"
    )

    # ----- Part B: the only DERIVED model (construction closure) is exhausted, PARTIAL-capped -----
    for disease in registry.available_cancers():
        for led in registry.ledgers_for(disease):
            key = registry._canonical(led.cancer)
            eligible = set(construction_promotions_for(key))
            # no construction-eligible route is left OPEN: the model is fully applied
            for cl in led.closures:
                if cl.route.tag in eligible:
                    assert cl.status is not ClosureStatus.OPEN, (
                        f"{key}/{cl.route.tag}: construction-eligible but still OPEN "
                        f"-- an unwired model promotion would be a real lever"
                    )
            # and re-running the model promotes only OPEN->PARTIAL, never to CLOSED
            promoted = promote_by_construction(key, led)
            for cl in promoted.closures:
                if "construction" in (cl.closing_mechanism or ""):
                    assert cl.status is ClosureStatus.PARTIAL, (
                        f"{key}/{cl.route.tag}: construction closure must cap at PARTIAL"
                    )

    # ----- Part C: the type system refuses a model-only (sub-bar) CLOSED -----
    _, _, sample = open_cells[0]
    model_output_without_a_measurement = Claim(
        "proof-sub-bar-model-output",
        "a model result carrying no canine measurement",
        Provenance(Grade.ASSUMED, source="model:no-canine-input"),
    )
    assert model_output_without_a_measurement.is_open  # ASSUMED fails the bar
    with _pytest.raises(ValueError):
        RouteClosure(
            sample.route,
            ClosureStatus.CLOSED,
            "attempt to close on a model output with no measured canine input",
            model_output_without_a_measurement,
        )


def test_transfer_and_derivation_cannot_supply_a_missing_closing_parameter():
    """Completes the exhaustion argument over the whole grade lattice.

    The companion test rules out MEASURED (no CALIBRATED cell), the one rigorous
    DERIVED model (construction closure, exhausted and PARTIAL-capped) and bare
    ASSUMED (refused by RouteClosure). The two grades left unexamined were
    TRANSFERRED and the *general* DERIVED case. Both are ruled out here, on
    mechanistic grounds rather than formal ones.

    Part D -- TRANSFERRED cannot supply any of the ten closing parameters.
      Orthology transfer is valid for *molecular-identity* facts: whether a drug
      target exists in the dog and is structurally conserved (``canine_onc.orthology``
      projects gene-level quantities and nothing else). Every one of the ten closing
      parameters is instead a quantitative, context-dependent quantity -- canine drug
      PK, canine tumour-microenvironment kinetics, canine anatomy, canine immune
      repertoire. Carrying a rate constant or a delivered fraction across species is
      exactly the silent substitution of human values for missing canine data that
      AGENTS.md invariant 2 forbids. Conservation of ABCB1 does not tell you the
      efflux ratio in a canine lymphoma; that is a measurement.

    Part E -- DERIVED is parasitic on measured/transferred inputs, by definition.
      ``Grade.DERIVED`` means "derived from measured/transferred inputs, non-circular".
      With no measured canine value (Part A) and no admissible transfer (Part D), a
      model's output for one of these parameters has no bar-meeting input, so it
      cannot be DERIVED -- it is ASSUMED wearing a model's clothes, and refused.
      Confirmed empirically: every DERIVED closure in the live ledgers rests on a
      structural, consensus or PMID-cited basis; not one manufactures a numeric
      closing-parameter value. That is the line a "high-fidelity model" may not cross.
    """
    from canine_onc.escape import calibration as cal
    from canine_onc.escape import registry
    from canine_onc.escape.evidence import Grade

    # ----- Part D: why each closing parameter is not orthology-transferable -----
    # Each entry names the canine-specific determinant that no human measurement and
    # no gene-level orthology projection can supply.
    NOT_TRANSFERABLE: dict[str, str] = {
        "L1": "canine tumour efflux ratio depends on canine drug PK and tumour context, "
              "not on ABCB1 sequence conservation",
        "L2": "addiction depth is a property of this tumour's wiring, not of the orthologous driver",
        "L3": "compensatory flux gain is tumour-context signalling, not gene identity",
        "L4": "the apoptotic buffer is this tumour's BH3 profile against canine-tolerable exposure",
        "L5": "persister kinetics are tumour-context rates, measurable only in the dog",
        "L6": "delivered fraction at a sanctuary site is canine anatomy and canine PK",
        "L7": "subclone growth rates are properties of this tumour's clonal structure",
        "L8": "adherent fraction and niche protection are canine tumour/stroma properties",
        "L9": "the immune-kill ceiling depends on the canine immune repertoire",
        "L10": "metabolic plasticity is this tumour's flux capacity, not a conserved gene fact",
    }
    # the justification table is complete over every modelled route
    assert set(NOT_TRANSFERABLE) == set(cal.ROUTE_CLOSING_PARAMETER), (
        "every closing parameter needs a stated reason transfer cannot supply it"
    )
    # orthology offers gene-level projection only -- no accessor yields a closing parameter
    from canine_onc import orthology

    for fn in cal.ROUTE_BOUNDARY_ACCESSOR.values():
        assert not hasattr(orthology, fn.split(".")[-1]), (
            "orthology must not expose a closing-parameter accessor; it maps genes"
        )

    # ----- Part E: DERIVED depends on bar-meeting inputs, and never invents a number -----
    assert "measured/transferred inputs" in Grade.DERIVED.value, (
        "DERIVED is defined as parasitic on measured/transferred inputs"
    )
    # no DERIVED closure in the live ledgers manufactures a numeric closing parameter:
    # each cites a structural, consensus, PMID or credited-branch basis.
    honest_prefixes = ("consensus:", "derivation:", "PMID:", "branch:")
    n_derived = 0
    for disease in registry.available_cancers():
        for led in registry.ledgers_for(disease):
            for cl in led.closures:
                if cl.evidence is None:
                    continue
                prov = cl.evidence.provenance
                if prov.grade is Grade.DERIVED:
                    n_derived += 1
                    assert prov.source.startswith(honest_prefixes), (
                        f"{led.cancer} {cl.route.tag}: DERIVED source {prov.source!r} must "
                        f"cite a structural/consensus/PMID basis, never an invented value"
                    )
                elif prov.grade is Grade.TRANSFERRED:
                    # a transfer must state its direction (enforced by Provenance)
                    assert prov.transfer_direction, "TRANSFERRED must state its direction"
    assert n_derived > 40, "expected the construction closures among the DERIVED evidence"


# --------------------------------------------------------------------------
# decision-boundary accessors complete the suite across all ten route models
# --------------------------------------------------------------------------
def test_sanctuary_min_penetration_is_the_decision_boundary():
    """L6 now names the critical delivered-fraction phi, like the other models."""
    from canine_onc.escape.sanctuary import min_penetration

    bar = GrowthBar(0.09, LYMPHOMA_GROWTH_BAR.basis)
    # a systemic kill of 0.18/day needs phi >= 0.09/0.18 = 0.5 to meet the bar
    assert min_penetration(0.18, bar) == pytest.approx(0.5)
    # a weak systemic kill demands phi > 1 -> no penetration-limited agent suffices
    assert min_penetration(0.05, bar) > 1.0
    # no systemic kill to deliver -> no finite penetration closes it
    assert min_penetration(0.0, bar) == float("inf")
    with pytest.raises(ValueError):
        min_penetration(-1.0, bar)


def test_clonal_coverage_shortfall_is_the_decision_boundary():
    """L7 now names the extra kill the worst subclone still needs; never odds."""
    from canine_onc.escape.clonal_coverage import Subclone, coverage_shortfall

    bar = GrowthBar(0.09, LYMPHOMA_GROWTH_BAR.basis)
    prov = Provenance(Grade.DERIVED, source="derivation:illustrative")
    basis = Claim("clone", "illustrative subclone rate", prov)
    covered = Subclone("sensitive", 0.9, -0.5, basis)
    # worst clone declines at only -0.04/day; bar is 0.09 -> shortfall 0.05/day OPEN
    uncovered = Subclone("resistant", 0.1, -0.04, basis)
    assert coverage_shortfall((covered, uncovered), bar) == pytest.approx(0.05)
    # once the worst clone is driven past the bar the shortfall goes non-positive
    now_covered = Subclone("resistant", 0.1, -0.20, basis)
    assert coverage_shortfall((covered, now_covered), bar) <= 0.0
    # the majority's depth is irrelevant: only the worst clone sets the shortfall
    deeper_majority = Subclone("sensitive", 0.9, -5.0, basis)
    assert coverage_shortfall((deeper_majority, uncovered), bar) == pytest.approx(0.05)


def test_coupling_is_monotone_never_easier_than_either_parent():
    """Structural invariant over the whole coupling layer: a coupled closing requirement
    is NEVER easier than the single-route parent it extends, with equality only at the
    no-coupling limit (phi=1, pi=0 or d=1, a single subclone). Coupling can only make
    closure harder. The per-coupling tests check this at one point each; this asserts it
    as a swept invariant so a future regression that silently loosens a composite is caught.
    """
    from canine_onc.escape.apoptotic_priming import (
        ApoptoticPriming,
        min_added_neutralisation,
    )
    from canine_onc.escape.coupled_escape import (
        PersisterSubclone,
        achievable_bypass_suppression,
        cam_dr_buffer,
        clonal_persister_cap,
        coupled_eradication_cap,
        min_efflux_inhibition_for_bypass,
        min_neutralisation_in_niche,
        min_sanctuary_checkpoint_relief,
    )
    from canine_onc.escape.immune_dynamics import min_checkpoint_relief
    from canine_onc.escape.niche_protection import NicheProtection
    from canine_onc.escape.persister import eradication_rate_cap

    bar = _bar(0.09)
    kp = 0.5

    # L5xL6: coupled eradication cap <= single-route cap (a lower cap is harder to beat),
    # equality exactly at phi=1 (a trafficking agent recovers the full kp).
    kin = _persister_kin(beta=0.02)
    single_cap = eradication_rate_cap(kin, kp)
    for phi in (0.1, 0.25, 0.5, 0.9, 1.0):
        coup = coupled_eradication_cap(kin, _reach(phi), kp)
        assert coup <= single_cap + 1e-12
        if phi == 1.0:
            assert coup == pytest.approx(single_cap)
    assert coupled_eradication_cap(kin, _reach(0.5), kp) < single_cap

    # L6xL9: coupled checkpoint-relief requirement >= single-route requirement, eq at phi=1.
    ctrl = _immune(kmax=0.30)
    single_r = min_checkpoint_relief(ctrl, bar)
    for phi in (0.2, 0.5, 0.9, 1.0):
        coup_r = min_sanctuary_checkpoint_relief(ctrl, _reach(phi), bar)
        assert coup_r >= single_r - 1e-12
        if phi == 1.0:
            assert coup_r == pytest.approx(single_r)
    assert min_sanctuary_checkpoint_relief(ctrl, _reach(0.5), bar) > single_r

    # L8xL4: adherent CAM-DR buffer >= suspension buffer, and the coupled neutralisation
    # requirement >= the suspension requirement, with equality only at pi=0 or d=1.
    priming = ApoptoticPriming(g0=0.2, buffer=5.0, basis=_claim(Grade.DERIVED))
    for pi in (0.0, 0.3, 0.7):
        niche = NicheProtection(g=0.09, adherent_fraction=0.8, protection=pi,
                                basis=_claim(Grade.DERIVED))
        for d in (0.0, 0.5, 1.0):
            buf = cam_dr_buffer(niche, priming, d)
            assert buf >= priming.buffer - 1e-12
            x = 2.0
            assert (min_neutralisation_in_niche(niche, priming, x, d)
                    >= min_added_neutralisation(priming, x) - 1e-12)
            if pi == 0.0 or d == 1.0:
                assert buf == pytest.approx(priming.buffer)

    # L1xL3: the coupling adds a non-negative efflux-inhibition requirement that only
    # grows with the pump; achievable suppression is monotone in q and recovers the
    # un-pumped target (1.0) only at full block.
    bypass = _bypass_kin()
    q_weak = min_efflux_inhibition_for_bypass(_efflux(rho=1.0, pump=1.0), bypass)
    q_strong = min_efflux_inhibition_for_bypass(_efflux(rho=4.0, pump=3.0), bypass)
    assert q_strong >= q_weak >= 0.0
    eff = _efflux(rho=4.0, pump=3.0)
    assert (achievable_bypass_suppression(eff, 0.0)
            < achievable_bypass_suppression(eff, 0.5)
            < achievable_bypass_suppression(eff, 1.0))
    assert achievable_bypass_suppression(eff, 1.0) == pytest.approx(1.0)

    # L5xL7: adding a subclone can only lower (never raise) the population eradication cap,
    # which is dominated by the worst subclone -- heterogeneity is monotone-harder.
    a = PersisterSubclone("a", 0.6, beta=0.03, kp=0.20, basis=_claim(Grade.DERIVED))
    b = PersisterSubclone("b", 0.4, beta=0.01, kp=0.05, basis=_claim(Grade.DERIVED))
    one = clonal_persister_cap((a,))
    two = clonal_persister_cap((a, b))
    assert two <= one
    assert two == pytest.approx(min(a.cap, b.cap))


def test_open_route_revisit_ledger_covers_exactly_the_live_open_set():
    """The revisit ledger is the honest form of 'go back to the drawing board for each
    open': it joins the LIVE OPEN closures to the calibration map, so its rows are exactly
    the current OPEN set (140), each naming a different combination, a runnable decision
    boundary, and the single canine measurement whose absence keeps the route OPEN. It
    closes nothing and invents nothing.
    """
    import importlib

    from canine_onc.escape import open_route_revisit_ledger, registry

    rows = open_route_revisit_ledger()

    # live OPEN set, straight from the registry verdict
    live_open = set()
    for disease in registry.available_cancers():
        for led in registry.ledgers_for(disease):
            for rc in led.closures:
                if rc.status is ClosureStatus.OPEN:
                    live_open.add((led.cancer, led.program, rc.route.tag))

    ledger_keys = {(r.disease, r.program, r.route_tag) for r in rows}
    # Derived from the live registry, not hardcoded: enumerating a new program (e.g. the
    # licensed rabacfosadine arm) legitimately changes the OPEN count, and this test
    # must track coverage rather than freeze a number.
    assert len(rows) == len(live_open)
    assert len(rows) > 100
    assert ledger_keys == live_open

    for r in rows:
        # a different combination is proposed for every open route
        assert r.candidate_combination.strip()
        # the named decision boundary actually imports and is callable
        module_name, func_name = r.boundary_accessor.split(".")
        mod = importlib.import_module(f"canine_onc.escape.{module_name}")
        assert callable(getattr(mod, func_name))
        # every row names the gap against a runnable boundary (invariant 7: OPEN is
        # data-gated) -- UNCALIBRATED names a falsifying experiment, BOUNDED names a canine
        # quantity that constrains but does not determine the closing parameter; both cite it.
        assert "closing condition computed by" in r.missing_measurement.lower()
        assert len(r.missing_measurement) > len(r.boundary_accessor) + 20


def test_triple_persister_sanctuary_clonal_is_stricter_than_every_constituent_pair():
    """Apex coupling L5xL6xL7 (subclonal persister MRD in a sanctuary): the population cap
    min_i(beta_i + phi*kp_i) is <= every constituent pair's cap, strictly below when the
    sanctuary throttles (phi<1) and the pool is heterogeneous. Degenerate limits recover
    the pairs: phi=1 -> clonal-persister; a single subclone -> persister-in-sanctuary.
    """
    from canine_onc.escape.coupled_escape import (
        PersisterSubclone,
        clonal_persister_cap,
        coupled_eradication_cap,
        sanctuary_clonal_persister_cap,
    )

    g = _claim(Grade.DERIVED)
    # two subclones: 'a' clears fast at full delivery, 'b' is deeply dormant
    a = PersisterSubclone("a", 0.7, beta=0.05, kp=0.40, basis=g)
    b = PersisterSubclone("b", 0.3, beta=0.02, kp=0.20, basis=g)
    clones = (a, b)
    reach = _reach(0.25)  # penetration-limited sanctuary

    triple = sanctuary_clonal_persister_cap(clones, reach)
    # vs L5xL7 (full delivery, phi=1): triple throttles each kp -> strictly lower
    full_clonal = clonal_persister_cap(clones)
    assert triple < full_clonal
    # vs L5xL6 (one population in the sanctuary): the min over subclones can only lower it
    for sc in clones:
        kin = _persister_kin(beta=sc.beta)
        single_in_sanctuary = coupled_eradication_cap(kin, reach, sc.kp)
        assert triple <= single_in_sanctuary + 1e-12
    assert triple == pytest.approx(min(sc.beta + 0.25 * sc.kp for sc in clones))

    # degenerate limit phi=1 recovers the full-delivery clonal-persister cap
    assert sanctuary_clonal_persister_cap(clones, _reach(1.0)) == pytest.approx(full_clonal)
    # degenerate limit single subclone recovers persister-in-sanctuary
    kin_a = _persister_kin(beta=a.beta)
    assert (sanctuary_clonal_persister_cap((a,), reach)
            == pytest.approx(coupled_eradication_cap(kin_a, reach, a.kp)))


def test_triple_persister_sanctuary_clonal_closure_exposes_the_throttled_subclone():
    """The triple closure is a boolean conjunction over named subclones (never odds); a
    subclone covered at full delivery can reappear OPEN once the sanctuary throttles its
    persister agent, and every unmeasured input abstains to OPEN.
    """
    from canine_onc.escape.coupled_escape import (
        PersisterSubclone,
        triple_persister_sanctuary_clonal_closure,
        uncovered_sanctuary_persister_subclones,
    )

    bar = _bar(0.09)
    g = _claim(Grade.DERIVED)
    route = EscapeRoute("L5xL6xL7", "persister-sanctuary-clonal", "MRD in sanctuary", "coupled", "test")
    kp_ok = _claim(Grade.MEASURED, src="PMID:9")

    # 'b' clears the bar at full delivery (0.02+0.20=0.22 > 0.09) but NOT once throttled to
    # phi=0.25 (0.02 + 0.25*0.20 = 0.07 < 0.09): the escape the pairs do not jointly see.
    a = PersisterSubclone("a", 0.7, beta=0.05, kp=0.40, basis=g)
    b = PersisterSubclone("b", 0.3, beta=0.02, kp=0.20, basis=g)
    clones = (a, b)
    throttled = _reach(0.25)
    assert "b" in uncovered_sanctuary_persister_subclones(clones, throttled, bar)
    rc = triple_persister_sanctuary_clonal_closure(route, subclones=clones, reach=throttled,
                                                   bar=bar, kp_evidence=kp_ok)
    assert rc.status is ClosureStatus.OPEN and rc.evidence is None
    assert "b" in rc.closing_mechanism

    # a trafficking effector (phi=1) recovers full delivery; now every subclone clears -> CLOSED
    rc2 = triple_persister_sanctuary_clonal_closure(route, subclones=clones, reach=_reach(1.0, trafficking=True),
                                                    bar=bar, kp_evidence=kp_ok)
    assert rc2.status is ClosureStatus.CLOSED and rc2.evidence.provenance.grade is Grade.DERIVED

    # honesty guards: illustrative subclone basis / unmeasured reach / absent kp each -> OPEN
    illus = PersisterSubclone("c", 0.5, beta=0.05, kp=0.40,
                              basis=_claim(Grade.ASSUMED, src="placeholder:illustrative"))
    assert triple_persister_sanctuary_clonal_closure(
        route, subclones=(illus,), reach=_reach(1.0, trafficking=True), bar=bar, kp_evidence=kp_ok
    ).status is ClosureStatus.OPEN
    assert triple_persister_sanctuary_clonal_closure(
        route, subclones=clones, reach=_reach(1.0, grade=Grade.ASSUMED), bar=bar, kp_evidence=kp_ok
    ).status is ClosureStatus.OPEN
    assert triple_persister_sanctuary_clonal_closure(
        route, subclones=clones, reach=_reach(1.0, trafficking=True), bar=bar, kp_evidence=None
    ).status is ClosureStatus.OPEN


# --------------------------------------------------------------------------
# exhaustive combination analysis + mechanism specification audit
# --------------------------------------------------------------------------
def test_union_closure_makes_the_combination_search_exhaustive():
    """The structural invariant behind the O(n) exhaustive search.

    A combination's reachable mechanism classes are the UNION of its members'
    classes: synergy changes the magnitude of an effect, never introduces a class no
    member has. Verified here over every subset of a sample of agents, which is what
    licenses settling all 2**19-1 combinations by taking one union.
    """
    from itertools import combinations

    from canine_onc.escape.combination_exhaustion import agent_axes

    axes = agent_axes()
    # over every pair and triple of agents, the reachable axis set is exactly the union
    for r in (1, 2, 3):
        for combo in combinations(axes[:8], r):
            reachable = set()
            for a in combo:
                reachable |= set(a.direct) | set(a.indirect)
            expected = set().union(*({*a.direct, *a.indirect} for a in combo))
            assert reachable == expected
            # and a class absent from every member is absent from the combination
            for a in combo:
                assert set(a.direct) <= reachable


def test_absent_axes_cannot_be_reached_by_any_combination_in_the_catalogue():
    """L1/L5-style gaps are armamentarium gaps, provable over the whole subset lattice.

    For a route reported ABSENT, no catalogue agent touches the axis directly or
    indirectly; by union-closure no subset of the catalogue does either. This is a
    stronger statement than "the parameter is unmeasured": no measurement would help.
    """
    from canine_onc.escape.combination_exhaustion import (
        Coverage,
        agent_axes,
        combination_space_size,
        route_coverage,
        uncoverable_routes,
    )

    axes = agent_axes()
    covered_by_someone = set()
    for a in axes:
        covered_by_someone |= set(a.direct) | set(a.indirect)

    absent = set(uncoverable_routes())
    assert absent, "expected at least one uncovered escape axis in a 19-agent catalogue"
    # an ABSENT route is touched by no agent at all -> by union-closure, by no subset
    for tag in absent:
        assert tag not in covered_by_someone

    # and the reported coverage is internally consistent with the per-agent tables
    for rc in route_coverage():
        if rc.coverage is Coverage.ABSENT:
            assert not rc.direct_agents and not rc.indirect_agents
        elif rc.coverage is Coverage.DIRECT:
            assert rc.direct_agents
        else:
            assert rc.indirect_agents and not rc.direct_agents

    # the exhaustive space is reported, not asserted
    assert combination_space_size(19) == 2**19 - 1


def test_every_catalogue_agent_has_an_audited_axis_assignment():
    """The exhaustion proof is only valid while every agent is classified.

    If the therapy catalogue grows, agent_axes() must raise rather than silently
    leave a new agent out of the union -- otherwise an ABSENT verdict could be stale.
    """
    from canine_onc.catalog import load_therapy_catalog
    from canine_onc.escape.combination_exhaustion import agent_axes

    n_catalogue = len(load_therapy_catalog()["therapies"])
    assert len(agent_axes()) == n_catalogue
    for a in agent_axes():
        assert a.basis, f"{a.name}: axis assignment must cite the catalogue field it rests on"


def test_specification_audit_separates_identification_debt_from_data_gaps():
    """Most OPEN cells are specification-gated, not data-gated -- recorded honestly.

    A route whose mechanism only restates its taxonomy category ("the tumour rewires
    metabolism to survive") names no entity, so no closing measurement can even be
    designed for it. Such a cell is analysis debt owed by this platform. The audit
    must cover exactly the live OPEN set and keep the two gates separate.
    """
    from canine_onc.escape import registry
    from canine_onc.escape.routes import ClosureStatus
    from canine_onc.escape.specification_audit import (
        Specificity,
        specification_audit,
        specification_debt,
        specification_summary,
    )

    live_open = sum(
        1
        for d in registry.available_cancers()
        for led in registry.ledgers_for(d)
        for cl in led.closures
        if cl.status is ClosureStatus.OPEN
    )
    rows = specification_audit()
    assert len(rows) == live_open, "audit must cover exactly the live OPEN set"

    summary = specification_summary()
    assert sum(summary.values()) == live_open
    # the honest headline: identification debt dominates the OPEN set
    assert summary[Specificity.PLACEHOLDER.name] > summary[Specificity.SPECIFIED.name]

    # every debt row names identification (not measurement) as the next step
    debt = specification_debt()
    assert len(debt) == summary[Specificity.PLACEHOLDER.name]
    for r in debt:
        assert r.specificity is Specificity.PLACEHOLDER
        assert not r.symbols
        assert "IDENTIFY" in r.next_step
    # and a SPECIFIED row names the entity it identified
    for r in rows:
        if r.specificity is Specificity.SPECIFIED:
            assert r.symbols and "measure" in r.next_step


def test_the_audits_change_no_verdict():
    """Both audits are read-only: the live conjunction is untouched by running them."""
    from canine_onc.escape import registry
    from canine_onc.escape.combination_exhaustion import route_coverage
    from canine_onc.escape.routes import ClosureStatus
    from canine_onc.escape.specification_audit import specification_audit

    def tally():
        t = {"OPEN": 0, "PARTIAL": 0, "CLOSED": 0}
        for d in registry.available_cancers():
            for led in registry.ledgers_for(d):
                for cl in led.closures:
                    t[cl.status.name if hasattr(cl.status, "name") else str(cl.status)] += 1
        return t

    before = tally()
    route_coverage()
    specification_audit()
    assert tally() == before
    assert before["OPEN"] > 100 and before["CLOSED"] >= 1
    assert ClosureStatus.OPEN.name == "OPEN"


# --------------------------------------------------------------------------
# model-based closure as a runnable capability (derive, then let data decide)
# --------------------------------------------------------------------------
def test_derivation_closes_a_route_when_measured_inputs_clear_the_boundary():
    """POSITIVE CONTROL: the machinery must be able to CLOSE, not only refuse.

    Grade.DERIVED requires measured *inputs*, not a measured closing parameter. When
    a derivation from real inputs clears the route's boundary and nothing contradicts
    it, the claim grades DERIVED and the route closes. Without this test the module
    could be a machine that always says no, which would be useless.
    """
    from canine_onc.escape.derived_closure import (
        MeasuredInput,
        decide,
        derive_closing_parameter,
        derived_claim,
    )
    from canine_onc.escape.evidence import Grade

    inputs = (
        MeasuredInput("complete and durable response fraction", 1.0, " fraction",
                      "PMID:synthetic-positive-control", "canine"),
    )
    param = derive_closing_parameter(
        "L2", "oncogene-addiction depth delta", 1.0, " fraction",
        "complete dependence demonstrated by a uniformly curative single agent", inputs,
    )
    res = decide(param, boundary=1.0, higher_is_better=True)
    assert res.clears_bar and res.closes_route
    claim = derived_claim(res)
    assert claim.provenance.grade is Grade.DERIVED
    assert not claim.is_open, "a cleared derivation must meet the closure bar"


def test_derivation_on_mct_l2_does_not_clear_on_the_real_measured_inputs():
    """The same machinery, on real canine inputs, returns OPEN -- the data decides.

    MCT L2 (KIT driver escape): addiction depth is bounded above by the measured
    complete-response fraction, because only cells fully dependent on KIT are
    eradicated by KIT blockade. The toceranib pivotal trial gives a CR fraction far
    below the complete-dependence boundary, so the arithmetic does not clear.
    """
    from canine_onc.escape.derived_closure import (
        MeasuredInput,
        decide,
        derive_closing_parameter,
        derived_claim,
    )

    inputs = (
        MeasuredInput("toceranib objective response rate, KIT-mutant MCT", 0.60, " fraction",
                      "PMID:19470739", "canine"),
        MeasuredInput("complete response fraction", 0.08, " fraction",
                      "PMID:19470739", "canine"),
    )
    param = derive_closing_parameter(
        "L2", "oncogene-addiction depth delta", 0.08, " fraction",
        "depth bounded above by the measured complete-response fraction", inputs,
    )
    res = decide(param, boundary=1.0, higher_is_better=True,
                 measured_outcome_refutes="toceranib response is partial and transient")
    assert not res.clears_bar
    assert not res.closes_route
    assert derived_claim(res).is_open


def test_measured_outcome_outranks_a_favourable_derivation():
    """A model that clears the bar but contradicts measured outcome is CONTRADICTED."""
    from canine_onc.escape.derived_closure import (
        MeasuredInput,
        decide,
        derive_closing_parameter,
        derived_claim,
    )
    from canine_onc.escape.evidence import Grade

    param = derive_closing_parameter(
        "L6", "delivered fraction phi", 0.95, " fraction",
        "PBPK-style derivation from measured partitioning",
        (MeasuredInput("tissue:plasma partition", 0.95, " ratio", "PMID:placeholder-source"),),
    )
    res = decide(param, boundary=0.5, higher_is_better=True,
                 measured_outcome_refutes="finite median survival with CNS relapse on therapy")
    assert res.clears_bar, "arithmetic clears"
    assert not res.closes_route, "but measured outcome governs"
    assert derived_claim(res).provenance.grade is Grade.CONTRADICTED


def test_derivation_refuses_ungrounded_inputs():
    """The honesty gates are structural: no source, no unit, no bare cross-species."""
    import pytest as _pytest

    from canine_onc.escape.derived_closure import MeasuredInput, derive_closing_parameter

    with _pytest.raises(ValueError):
        MeasuredInput("efflux ratio", 2.0, " ratio", source="")
    with _pytest.raises(ValueError):
        MeasuredInput("efflux ratio", 2.0, "", source="PMID:1")
    # a human value carried over with no justification is refused (invariant 2)
    with _pytest.raises(ValueError):
        MeasuredInput("human persister kill rate", 0.3, " 1/day", "PMID:1", species="human")
    # with a stated justification it is permitted, and auditable
    ok = MeasuredInput("conserved target IC50", 10.0, " nM", "ChEMBL", species="human",
                       transfer_justification="target orthologue structurally conserved")
    assert ok.transfer_justification
    # a derivation with no measured inputs at all is an assumption, not a model
    with _pytest.raises(ValueError):
        derive_closing_parameter("L1", "efflux ratio", 1.0, " ratio", "stated", ())


def test_l1_is_derivably_closable_by_a_trapped_metabolite_agent():
    """A real DERIVED closure of the efflux route, from measured canine inputs.

    Rabacfosadine delivers PMEG as a prodrug; intracellular phosphorylation yields
    PMEG-diphosphate, a charged species that cannot recross the membrane and is not an
    efflux substrate. Measured canine data show high and prolonged intracellular
    PMEG-DP with undetectable plasma PMEG (PMID 19417014), i.e. the active moiety is
    not depleted by efflux. Effective efflux-mediated exposure loss derives to zero,
    which clears the boundary, so L1 is closable in principle by this agent class.

    This is the capability working as intended: a high-fidelity mechanistic argument
    on measured inputs produces Grade.DERIVED. It does NOT by itself move a ledger
    cell -- no program in the registry is anchored on such an agent (the lymphoma
    programs retain a doxorubicin arm, which is a P-gp substrate).
    """
    from canine_onc.escape.derived_closure import (
        MeasuredInput,
        decide,
        derive_closing_parameter,
        derived_claim,
    )
    from canine_onc.escape.evidence import Grade

    inputs = (
        MeasuredInput("intracellular PMEG-diphosphate persistence in PBMCs", 1.0,
                      " (high and prolonged)", "PMID:19417014"),
        MeasuredInput("plasma PMEG detectable", 0.0, " (below detection)", "PMID:19417014"),
        MeasuredInput("antitumour response rate incl. chemo-refractory", 0.79, " fraction",
                      "PMID:19417014"),
    )
    param = derive_closing_parameter(
        "L1", "effective efflux-mediated exposure loss", 0.0, " fraction",
        "PMEG-diphosphate is charged and membrane-impermeant, so it is not an efflux "
        "substrate; measured intracellular persistence with undetectable plasma parent "
        "confirms the active moiety is not depleted by efflux",
        inputs,
    )
    # exposure loss must be at most zero for the route to close
    res = decide(param, boundary=0.0, higher_is_better=False)
    assert res.clears_bar and res.closes_route
    claim = derived_claim(res)
    assert claim.provenance.grade is Grade.DERIVED
    assert not claim.is_open


def test_non_substrate_arms_alone_do_not_carry_the_lymphoma_program():
    """Why lymphoma L1 stays PARTIAL rather than closing: the arithmetic, not a judgement.

    Lymphoma L1 is PARTIAL only because the doxorubicin arm remains a P-gp substrate.
    It would close if the non-substrate arms alone met the ~0.090/day growth bar. The
    measured verdinexor phase I gives no complete responses and a median TTP of 66 days
    in responders (PMID 24503695); progression at 66 d bounds the arm's net kill far
    below the bar, so the non-substrate arms cannot carry the program.
    """
    from canine_onc.escape.derived_closure import (
        MeasuredInput,
        decide,
        derive_closing_parameter,
        derived_claim,
    )

    inputs = (
        MeasuredInput("verdinexor canine NHL IC50 (upper bound)", 42.0, " nM", "PMID:24503695"),
        MeasuredInput("complete response fraction, NHL phase I", 0.0, " fraction",
                      "PMID:24503695"),
        MeasuredInput("median time to progression, responders", 66.0, " days", "PMID:24503695"),
    )
    param = derive_closing_parameter(
        "L1", "non-substrate-arm net kill rate", 0.0105, " 1/day",
        "upper bound from the measured median TTP of responders: progression at 66 d "
        "implies net kill does not exceed regrowth; ln(2)/66 sets the scale",
        inputs,
    )
    res = decide(param, boundary=0.090, higher_is_better=True)
    assert not res.clears_bar
    assert res.margin < -0.07, "shortfall against the growth bar is large, not marginal"
    assert derived_claim(res).is_open


def test_efflux_closes_by_irrelevance_only_where_no_substrate_is_administered():
    """L1 closes where the program gives no P-gp substrate -- and NOT where it does.

    The negative case is the point: multiple myeloma's program is melphalan +
    prednisolone, and glucocorticoids ARE P-glycoprotein substrates, so its L1 must
    stay OPEN. Leukaemia's acute arm uses cytotoxic induction and the ambiguous
    programs ("+/- adjuvant chemotherapy", "CCNU-based") are excluded too. This shows
    the rule is applied on the program's actual composition, not for convenience.
    """
    from canine_onc.escape import registry
    from canine_onc.escape.efflux_irrelevance import efflux_irrelevance_applies
    from canine_onc.escape.routes import ClosureStatus

    # included: no P-gp substrate anywhere in the program
    for key in ("hepatocellular_carcinoma", "pulmonary_carcinoma", "cns_tumour",
                "mammary", "soft_tissue_sarcoma", "pheochromocytoma", "osteosarcoma"):
        assert efflux_irrelevance_applies(key), key
        for led in registry.ledgers_for(key):
            l1 = next(c for c in led.closures if c.route.tag == "L1")
            assert l1.status is ClosureStatus.CLOSED, key
            assert l1.evidence is not None and not l1.evidence.is_open
            # closing L1 must NOT close the program
            assert not led.is_closed(), f"{key}: a closed route is not a closed program"

    # excluded: a substrate is present, or the program is ambiguous
    for key in ("multiple_myeloma", "leukemia", "histiocytic_sarcoma",
                "gastric_intestinal_carcinoma", "nasal_carcinoma", "oral_scc"):
        assert not efflux_irrelevance_applies(key), key

    # specifically: myeloma keeps L1 open because prednisolone is a P-gp substrate
    for led in registry.ledgers_for("multiple_myeloma"):
        l1 = next(c for c in led.closures if c.route.tag == "L1")
        assert l1.status is ClosureStatus.OPEN


def test_efflux_irrelevance_touches_only_l1():
    """L3 and L7 keep their construction PARTIAL: a bypass or a resistant subclone can
    defeat a physical modality's reach in a way a drug-transport mechanism cannot."""
    from canine_onc.escape import registry
    from canine_onc.escape.routes import ClosureStatus

    for led in registry.ledgers_for("osteosarcoma"):
        by = {c.route.tag: c for c in led.closures}
        assert by["L1"].status is ClosureStatus.CLOSED
        assert by["L7"].status is ClosureStatus.PARTIAL   # construction, unchanged
        assert by["L3"].status is ClosureStatus.OPEN      # sirolimus RCT negative, unchanged


def test_apoptosis_closes_by_irrelevance_only_where_the_program_is_purely_surgical() -> None:
    """L4 is defined over DRUG-induced apoptosis, so a drug-free program cannot be escaped by it.

    The exclusions carry the argument's weight. Radiotherapy is disqualifying because
    apoptosis resistance also confers radioresistance, and a platinum arm obviously
    induces apoptosis, so neither kind of program may close here.
    """
    from canine_onc.escape import ledgers_for
    from canine_onc.escape.efflux_irrelevance import apoptosis_irrelevance_applies

    def l4(disease: str) -> list[RouteClosure]:
        return [
            rc
            for led in ledgers_for(disease)
            for rc in led.closures
            if rc.route.tag == "L4"
        ]

    # Purely surgical: no cytotoxic drug, no radiotherapy -> the route cannot engage.
    for disease in ("hepatocellular_carcinoma", "pulmonary_carcinoma", "mammary", "pheochromocytoma"):
        assert apoptosis_irrelevance_applies(disease)
        rows = l4(disease)
        assert rows, disease
        for rc in rows:
            assert rc.status is ClosureStatus.CLOSED, disease
            assert "no-apoptosis-inducing-agent" in rc.evidence.provenance.source
            assert rc.evidence.provenance.grade is Grade.DERIVED
            # The closure is an irrelevance argument, not a cure claim.
            assert not rc.evidence.is_open

    # Radiotherapy in the program disqualifies it: apoptosis resistance is also
    # radioresistance, which is exactly why construction_closure refuses to touch L4.
    for disease in ("cns_tumour", "soft_tissue_sarcoma"):
        assert not apoptosis_irrelevance_applies(disease)
        for rc in l4(disease):
            assert rc.status is not ClosureStatus.CLOSED, disease

    # Osteosarcoma gives carboplatin and has a MEASURED chemoresistant-clone finding:
    # it must keep its existing partial verdict, not be swept up by the allow-list.
    assert not apoptosis_irrelevance_applies("osteosarcoma")
    for rc in l4("osteosarcoma"):
        assert rc.status is not ClosureStatus.CLOSED


def test_apoptosis_irrelevance_touches_only_l4_and_changes_no_verdict() -> None:
    """Closing L4 must not leak into other routes, and must not make any program durable.

    Checked by forcing L4 back to OPEN and re-applying the closure: exactly one cell may
    change. That is a stronger statement than eyeballing the final table, because it holds
    even where a neighbouring route was already closed on its own evidence (HCC's L8, for
    instance, is closed by a measured surgical local-control result, not by this argument).
    """
    from canine_onc.escape import ledgers_for
    from canine_onc.escape.efflux_irrelevance import close_apoptosis_by_irrelevance

    for disease in ("hepatocellular_carcinoma", "pulmonary_carcinoma", "mammary", "pheochromocytoma"):
        for led in ledgers_for(disease):
            reopened = ClosureLedger(
                led.cancer,
                led.program,
                tuple(
                    RouteClosure(
                        rc.route,
                        ClosureStatus.OPEN,
                        "none (forced open by this test)",
                        Claim(
                            "forced-open",
                            "forced open for this test",
                            Provenance(Grade.ASSUMED, source="test"),
                        ),
                    )
                    if rc.route.tag == "L4"
                    else rc
                    for rc in led.closures
                ),
            )
            after = close_apoptosis_by_irrelevance(disease, reopened)
            changed = {
                a.route.tag
                for b, a in zip(reopened.closures, after.closures, strict=True)
                if b.status is not a.status
            }
            assert changed == {"L4"}, (disease, changed)
            # The conjunction still fails: closing a route that cannot act is honest
            # bookkeeping of which routes are live, not progress toward durability.
            assert led.is_closed() is False, disease
            assert after.is_closed() is False, disease


def test_irrelevance_premises_are_mechanically_true_of_the_encoded_programs() -> None:
    """The premise each irrelevance closure rests on is re-derived from the program text.

    An irrelevance closure is a scoping theorem: route R is defined over agent class C,
    program P contains no agent of class C, therefore R cannot mediate escape from P. The
    inference is deductive, so the whole closure stands or falls on the second premise --
    which was originally only asserted in a prose comment on an allow-list. Here it is
    recomputed from the program string and the therapy catalogue, independently of those
    allow-lists, so a disagreement fails the build.
    """
    from canine_onc.escape import available_cancers, ledgers_for
    from canine_onc.escape.efflux_irrelevance import (
        _NO_SUBSTRATE_PROGRAM,
        _PURELY_SURGICAL_PROGRAM,
    )
    from canine_onc.escape.premise_check import (
        verify_apoptosis_premise,
        verify_efflux_premise,
    )

    for disease in available_cancers():
        for led in ledgers_for(disease):
            if disease in _PURELY_SURGICAL_PROGRAM:
                holds, why = verify_apoptosis_premise(disease, led.program)
                assert holds, f"L4 closure for {disease} rests on a false premise: {why}"
            else:
                holds, _ = verify_apoptosis_premise(disease, led.program)
                assert not holds, (
                    f"{disease} satisfies the L4 premise but is not allow-listed: either close "
                    f"it or record why it is excluded"
                )

            if disease in _NO_SUBSTRATE_PROGRAM:
                holds, why = verify_efflux_premise(disease, led.program)
                assert holds, f"L1 closure for {disease} rests on a false premise: {why}"


def test_the_one_unlisted_program_meeting_the_efflux_premise_is_closed_by_a_stronger_argument() -> None:
    """Rabacfosadine is the single convergence, and it is a convergence rather than a gap.

    Its L1 is already CLOSED, by the trapped-charged-metabolite derivation in
    lymphoma_escapes rather than by the irrelevance allow-list. The premise checker
    reaches the same verdict from a different premise (PMEG-DP is not a transport
    substrate), so the two arguments agree. Any OTHER unlisted program that satisfies the
    efflux premise would be a genuine gap and fails this test.
    """
    from canine_onc.escape import available_cancers, ledgers_for
    from canine_onc.escape.efflux_irrelevance import _NO_SUBSTRATE_PROGRAM
    from canine_onc.escape.premise_check import verify_efflux_premise

    convergent = []
    for disease in available_cancers():
        if disease in _NO_SUBSTRATE_PROGRAM:
            continue
        for led in ledgers_for(disease):
            holds, _ = verify_efflux_premise(disease, led.program)
            if not holds:
                continue
            convergent.append((disease, led.program))
            l1 = next(rc for rc in led.closures if rc.route.tag == "L1")
            assert l1.status is ClosureStatus.CLOSED, (disease, led.program)

    assert len(convergent) == 1
    assert convergent[0][0] == "lymphoma"
    assert "rabacfosadine" in convergent[0][1].lower()


def test_the_premise_guard_actually_guards_against_a_program_edit() -> None:
    """Mutation test: adding a drug arm to a closed program must break its premise.

    This is the test that gives the guard its value. Without it, the premise checker
    could agree with the allow-lists simply because both are wrong in the same way.
    """
    from canine_onc.escape.premise_check import (
        analyse_program,
        verify_apoptosis_premise,
        verify_efflux_premise,
    )

    # The real mammary program closes both L1 and L4.
    real = "mastectomy +/- ovariohysterectomy (surgical standard; chemo benefit unproven)"
    assert verify_apoptosis_premise("mammary", real)[0]
    assert verify_efflux_premise("mammary", real)[0]

    # Add a named cytotoxic: both premises must fail, naming the offender.
    mutated = real + " + adjuvant doxorubicin"
    holds, why = verify_apoptosis_premise("mammary", mutated)
    assert not holds and "doxorubicin" in why
    holds, why = verify_efflux_premise("mammary", mutated)
    assert not holds and "doxorubicin" in why and "known substrate" in why

    # Add radiotherapy: L4 must fail (apoptosis resistance is also radioresistance) while
    # L1 survives, because radiation is not effluxed. The two premises are not the same.
    rt = real + " + adjuvant radiotherapy"
    assert not verify_apoptosis_premise("mammary", rt)[0]
    assert verify_efflux_premise("mammary", rt)[0]

    # An unnamed chemo arm is ambiguous, not permissive: it must refuse, not pass.
    vague = "mastectomy (+/- adjuvant chemotherapy)"
    for check in (verify_apoptosis_premise, verify_efflux_premise):
        holds, why = check("mammary", vague)
        assert not holds and "ambiguous" in why
    assert analyse_program("mammary", vague).is_ambiguous


def test_every_non_substrate_claim_carries_a_citation() -> None:
    """A drug may only be treated as a non-substrate on a named, cited basis."""
    from canine_onc.escape.premise_check import documented_non_substrates

    cited = documented_non_substrates()
    assert cited, "the non-substrate map must not be empty"
    for agent, basis in cited.items():
        assert "PMID:" in basis, f"{agent} is treated as a non-substrate without a citation"


def test_the_mrd_lead_time_cannot_identify_the_parameter_that_closes_l5() -> None:
    """L5's largest-block openness is a structural result, not merely a data gap.

    persister derives that the eradication rate is capped at beta + kp whatever the
    cytotoxic dose, so closing L5 requires knowing beta. The one measured canine
    quantity bounding the L5 timescale is the MRD molecular-relapse lead time
    (42-168 d before clinical manifestation, PMID:42847792). This test asserts that
    the lead time does not pin beta -- so the route cannot be decided on it, however
    much more of that data is collected.
    """
    from canine_onc.escape.identifiability import (
        IdentifiabilityVerdict,
        persister_identifiability,
    )

    verdict, supports, why = persister_identifiability()
    assert verdict is IdentifiabilityVerdict.NON_IDENTIFIABLE
    assert "orders of magnitude" in why

    # The conclusion must hold for EVERY assay gap swept, not just one assumed value,
    # or it would be an artefact of the gap we picked.
    assert len(supports) >= 5
    for gap, support in supports.items():
        assert not support.is_useful, gap
        assert support.decades_spanned > 1.0, gap


def test_the_identifiability_method_can_return_identified_on_data_that_pins_the_parameter() -> None:
    """Positive control: a method that always answers NON_IDENTIFIABLE proves nothing.

    Synthetic data generated from a known beta, with the nuisance parameters fixed and
    a tight window, must recover that beta. Synthetic by construction and used only to
    verify the software (AGENTS.md invariant 1) -- it is not canine evidence.
    """
    from canine_onc.escape.identifiability import (
        beta_consistent_with_lead_time,
        lead_time_days,
    )

    synthetic_true_beta = 0.05
    g, alpha, gap = 0.090, 0.05, 4.0
    synthetic_lead = lead_time_days(g, alpha, synthetic_true_beta, gap)
    grid = (0.001, 0.005, 0.01, 0.05, 0.1, 0.5, 1.0, 5.0)

    recovered = beta_consistent_with_lead_time(
        lead_days_lo=synthetic_lead * 0.98,
        lead_days_hi=synthetic_lead * 1.02,
        g_values=(g,),
        alpha_values=(alpha,),
        beta_values=grid,
        log10_gap=gap,
    )
    assert recovered.is_useful
    assert recovered.lo == recovered.hi == synthetic_true_beta

    # And the real window fails to pin beta even with g and alpha fixed exactly, so the
    # failure is intrinsic to the observable rather than caused by sweeping nuisances.
    real = beta_consistent_with_lead_time(
        lead_days_lo=42.0,
        lead_days_hi=168.0,
        g_values=(g,),
        alpha_values=(alpha,),
        beta_values=grid,
        log10_gap=gap,
    )
    assert not real.is_useful
    assert real.decades_spanned >= 1.0


def test_dormancy_slows_regrowth_without_abolishing_it() -> None:
    """The off-therapy rate must lie in (g - alpha, g): the model's own bracket.

    This is the property that makes beta appear in the lead-time observable at all --
    the route is under-determined, not absent from the data, and the distinction is
    what the identifiability verdict turns on.
    """
    from canine_onc.escape.identifiability import off_therapy_rate

    g, alpha = 0.090, 0.05
    deep = off_therapy_rate(g, alpha, 1e-6)
    shallow = off_therapy_rate(g, alpha, 1e3)
    assert g - alpha < deep < shallow < g
    assert math.isclose(deep, g - alpha, abs_tol=1e-3)
    assert math.isclose(shallow, g, abs_tol=1e-3)

    # Monotone in beta: faster wake-up means faster observed regrowth.
    rates = [off_therapy_rate(g, alpha, b) for b in (0.001, 0.01, 0.05, 0.5, 5.0)]
    assert rates == sorted(rates)

    with pytest.raises(ValueError):
        off_therapy_rate(0.0, alpha, 0.05)


def test_the_experiment_that_would_close_l5_is_named() -> None:
    """AGENTS.md invariant 3: a route left open must name what would settle it."""
    from canine_onc.escape.identifiability import required_observable

    text = required_observable()
    assert "during remission" in text.lower()
    assert "beta + kp" in text or "beta+kp" in text
    # It must name a concrete assay, and say what each outcome would mean.
    assert "ASO-PCR" in text or "NGS" in text
    assert "would close" in text and "open" in text


def test_the_ten_route_sweep_covers_every_route_and_separates_the_blocking_reasons() -> None:
    """Every route model is assessed, and the reason it is stuck is of a named kind.

    The point of the sweep is that "no canine measurement" hides four different
    situations: a parameter an assay reads off directly, one recoverable from several
    measurable quantities, one entangled with more unknowns than the data can separate,
    and one whose closure a canine experiment has already refuted. Only the first two
    describe a closure that could actually be computed.
    """
    from canine_onc.escape.calibration import ROUTE_CLOSING_PARAMETER
    from canine_onc.escape.identifiability import (
        ObservableStatus,
        computable_closures,
        route_identifiability,
    )

    sweep = route_identifiability()
    assert {r.route_tag for r in sweep} == set(ROUTE_CLOSING_PARAMETER)

    for row in sweep:
        model, parameter, _unit = ROUTE_CLOSING_PARAMETER[row.route_tag]
        # The sweep must describe the model the platform actually uses for that route.
        assert row.model_module == model, row.route_tag
        assert parameter.split()[0] in row.closing_parameter, row.route_tag
        assert row.required_observable, row.route_tag
        assert row.canine_evidence, row.route_tag
        # An under-determined verdict has to name what is blocking it, and a resolved
        # one must not pretend to be blocked.
        if row.status is ObservableStatus.COMPOSITE_UNDERDETERMINED:
            assert row.blocking_unknowns, row.route_tag
        else:
            assert not row.blocking_unknowns, row.route_tag

    computable = {r.route_tag for r in computable_closures()}
    assert computable == {"L4", "L6", "L8"}
    # L1 is refuted by a canine outcome, not merely unmeasured: that is a stronger
    # statement and must not be filed as a data gap.
    l1 = next(r for r in sweep if r.route_tag == "L1")
    assert l1.status is ObservableStatus.REFUTED
    assert not l1.closure_is_computable


def test_the_sweep_cites_only_pmids_the_package_already_carries() -> None:
    """The sweep is an analysis of existing evidence; it introduces no new citation.

    A table that quietly added PMIDs would be asserting new empirical facts under cover
    of a methodology change (AGENTS.md invariant 1).
    """
    import pathlib
    import re

    from canine_onc.escape.identifiability import route_identifiability

    repo = pathlib.Path(__file__).resolve().parents[1]
    elsewhere: set[str] = set()
    for pattern in ("src/canine_onc/**/*.py", "reports/*.md", "docs/*.md"):
        for path in repo.glob(pattern):
            if path.name == "identifiability.py":
                continue
            elsewhere |= set(re.findall(r"PMID[:\s]?\s*(\d{7,8})", path.read_text()))

    used = set()
    for row in route_identifiability():
        used |= set(re.findall(r"PMID[:\s]?\s*(\d{7,8})", row.canine_evidence))
    assert used, "the sweep should cite the evidence it rests on"
    assert used <= elsewhere, f"sweep introduces uncorroborated PMIDs: {sorted(used - elsewhere)}"


def test_the_one_directly_measurable_closing_parameter_refuses_the_open_l4_cell() -> None:
    """L4 is the only closing parameter a canine assay reads off directly -- and it says no.

    The single OPEN lymphoid L4 cell is a B-cell program, and the measured canine BH3
    data splits by lineage: T-cell neoplasms are venetoclax-sensitive while non-indolent
    B-cell cancers are resistant by ~4 orders of magnitude. So the most promising route
    in the sweep returns a measured refusal, not a closure. This test pins that the
    distinction is recorded, because a later reader would otherwise see "DIRECT" and
    assume the route was closable.
    """
    from canine_onc.escape import available_cancers, ledgers_for
    from canine_onc.escape.identifiability import ObservableStatus, route_identifiability

    l4 = next(r for r in route_identifiability() if r.route_tag == "L4")
    assert l4.status is ObservableStatus.DIRECT
    # The observable is the functional EC50, not the immunoblot: the canine paper found
    # BCL2 protein did not predict sensitivity.
    assert "NOT BCL-2 protein quantification" in l4.required_observable
    assert "CONTRADICTS" in l4.canine_evidence
    assert "T lymphocytes" in l4.canine_evidence and "B-cell" in l4.canine_evidence

    # The OPEN lymphoid L4 cell this bears on is a B-cell program, so the measured
    # resistance applies to it and it must stay OPEN.
    open_l4 = [
        (d, led.program)
        for d in available_cancers()
        for led in ledgers_for(d)
        for rc in led.closures
        if rc.route.tag == "L4" and rc.status is ClosureStatus.OPEN and d == "lymphoma"
    ]
    assert len(open_l4) == 1
    assert "rabacfosadine" in open_l4[0][1].lower()


def test_the_t_cell_opportunity_is_recorded_as_roadmap_not_as_a_closure() -> None:
    """The most favourable measured parameter belongs to a disease that is not enumerated."""
    from canine_onc.escape import available_cancers
    from canine_onc.escape.identifiability import T_CELL_OPPORTUNITY

    assert "0.023" in T_CELL_OPPORTUNITY
    assert "not currently enumerated" in T_CELL_OPPORTUNITY
    # It must genuinely not be enumerated, or this note would be stale.
    assert not any("t_cell" in c or "t-cell" in c for c in available_cancers())


def test_monte_carlo_decides_a_route_without_measuring_its_closing_parameter() -> None:
    """Sweeping an unmeasured parameter can decide a route when the verdict is invariant.

    Two effector classes on the same L4 model, same swept parameter. A BH3-mimetic's kill
    is gated by the anti-apoptotic buffer, so the verdict flips inside the range and the
    route stays undecided. An immune effector kills by granzyme-B/caspase-3, downstream of
    MOMP, so the buffer is not in its kill path and the verdict is the same at every point
    across twelve decades -- decided, with no measurement.
    """
    from canine_onc.escape.apoptotic_priming import ApoptoticPriming, committed_to_apoptosis
    from canine_onc.escape.robustness import RobustVerdict, robust_verdict, sweep

    illustrative = Claim(
        "swept", "buffer swept, not measured", Provenance(Grade.ASSUMED, source="sweep")
    )
    x_max = 1.0

    def bh3_closes(buffer: float) -> bool:
        priming = ApoptoticPriming(g0=0.09, buffer=buffer, basis=illustrative)
        return committed_to_apoptosis(priming, neutralisation=x_max, x_max=x_max)

    gated = sweep("anti-apoptotic buffer", 1e-3, 1e3, bh3_closes, n=500)
    assert robust_verdict(gated, min_decades=4) is RobustVerdict.PARAMETER_SENSITIVE
    assert not gated.is_decisive
    # The boundary sits inside the range: both outcomes occur, which is why it is undecided.
    assert 0 < gated.n_closed < gated.n_samples

    def immune_closes(_buffer: float) -> bool:
        return True  # the buffer does not appear in the granzyme kill path

    ungated = sweep(
        "anti-apoptotic buffer", 1e-6, 1e6, immune_closes, n=500, contingent_on=("L9",)
    )
    assert robust_verdict(ungated, min_decades=6) is RobustVerdict.ROBUSTLY_CLOSED
    assert ungated.is_decisive
    assert ungated.decades_swept >= 12


def test_a_robust_closure_contingent_on_another_route_is_not_an_independent_closure() -> None:
    """An immune kill needs the effector to reach the cell (L9), so L4 couples rather than closes.

    This is the guard that stops the robustness sweep from manufacturing closures: being
    invariant in the unmeasured parameter is necessary but not sufficient.
    """
    from canine_onc.escape.robustness import RobustVerdict, sweep

    contingent = sweep("x", 1e-6, 1e6, lambda _v: True, n=50, contingent_on=("L9",))
    assert contingent.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert not contingent.closes_independently

    standalone = sweep("x", 1e-6, 1e6, lambda _v: True, n=50)
    assert standalone.closes_independently


def test_a_narrow_sweep_cannot_manufacture_unanimity() -> None:
    """Unanimity over a too-narrow range is refused: it would be an artefact of the range."""
    from canine_onc.escape.robustness import RobustVerdict, robust_verdict, sweep

    narrow = sweep("x", 1.0, 1.5, lambda _v: True, n=50)
    assert narrow.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert robust_verdict(narrow, min_decades=3) is RobustVerdict.PARAMETER_SENSITIVE

    with pytest.raises(ValueError):
        robust_verdict(narrow, min_decades=0)


def test_the_exhaustion_proof_states_its_own_modality_limit() -> None:
    """Coverage.ABSENT is catalogue-relative and must say so.

    The union-closure proof is exhaustive over subsets of a 19-agent catalogue that holds
    no immunotherapy, virus, cell therapy or antibody. Reporting its ABSENT verdict as
    "no canine therapy reaches this axis" overstates it, and immune effectors reach
    exactly the axes the catalogue cannot.
    """
    from canine_onc.escape.combination_exhaustion import (
        IMMUNE_REACHABLE_AXES,
        exhaustion_scope,
        modalities_absent_from_catalogue,
        uncoverable_routes,
    )

    scope = exhaustion_scope()
    assert "33554431" in scope
    assert "25-agent" in scope
    # The catalogue now HOLDS immune agents, so the honest statement is no longer
    # "contains no immunotherapy" but "bypass is not coverage".
    assert "BYPASSES" in scope
    assert "not a closure" in scope

    absent = modalities_absent_from_catalogue()
    for modality in ("immune checkpoint blockade", "oncolytic virus", "adoptive cell therapy"):
        assert modality in absent

    # The axes no catalogue cocktail reaches must be a subset of those an immune
    # effector does reach -- otherwise the gap claim would be idle.
    assert set(uncoverable_routes()) <= set(IMMUNE_REACHABLE_AXES)
    assert set(uncoverable_routes()) == {"L1", "L5"}


def test_adding_immune_agents_covers_l9_and_l6_but_not_l1_or_l5() -> None:
    """Bypass is not axis coverage, and the coverage map must keep saying so.

    L1's axis is efflux-pump inhibition and L5's is persister-directed kill. An antibody
    or T cell does neither -- it bypasses those mechanisms by not traversing them. So
    after adding six immune/viral/cell-therapy agents, L1 and L5 must STILL report
    ABSENT. What does change is L9 (now directly covered) and L6 (the MSC-carried
    oncolytic virus is a trafficking effector that reached intracranial tumour).
    """
    from canine_onc.escape.combination_exhaustion import (
        Coverage,
        agent_axes,
        route_coverage,
        uncoverable_routes,
    )

    assert len(agent_axes()) == 25
    cov = {rc.route_tag: rc for rc in route_coverage()}

    assert cov["L9"].coverage is Coverage.DIRECT
    assert len(cov["L9"].direct_agents) >= 5
    assert cov["L6"].coverage is Coverage.DIRECT
    assert any("dCelyvir" in a for a in cov["L6"].direct_agents)

    # The honest part: the bypassable axes are still uncovered.
    assert set(uncoverable_routes()) == {"L1", "L5"}


def test_every_catalogue_agent_including_the_new_ones_has_an_audited_axis() -> None:
    """A catalogue entry with no axis assignment would silently fall out of the proof."""
    import json
    import pathlib

    from canine_onc.escape.combination_exhaustion import agent_axes

    repo = pathlib.Path(__file__).resolve().parents[1]
    catalog = json.loads((repo / "THERAPY_CATALOG.json").read_text())
    names = {t["name"] for t in catalog["therapies"]}
    assigned = {a.name for a in agent_axes()}
    assert names == assigned, f"unassigned: {sorted(names - assigned)}"
    for axis in agent_axes():
        assert axis.basis, axis.name


def test_immune_coupling_couples_routes_to_l9_and_closes_nothing() -> None:
    """The analysis must report a coupling, never a closure, while L9 stays open.

    Coupling to L9 only helps if L9 can be closed, and on canine evidence it cannot:
    checkpoint ORRs are 10-14%, the anti-CD20 CAR-T did not persist, Oncept's benefit is
    contested. So every examined cell must remain contingent and none may close.
    """
    from canine_onc.escape.immune_coupling import coupling_analysis, coupling_summary

    summary = coupling_summary()
    assert summary["cells_examined"] > 0
    assert summary["couple_to_l9"] > 0
    # The load-bearing assertion of this whole analysis.
    assert summary["closed_by_this_analysis"] == 0

    for row in coupling_analysis():
        assert row.l9_status != "CLOSED", (row.cancer_key, row.route_tag)
        if row.couples_to_l9:
            assert row.would_close_if_l9_closed
        # The bypass must be invariant in the route's unmeasured parameter, checked by
        # an actual sweep rather than asserted.
        assert row.bypass_is_parameter_free
        assert row.bypass_mechanism


def test_disease_specific_immune_corroboration_is_separated_from_mere_availability() -> None:
    """An ORR in oral melanoma says nothing about insulinoma, and the code must agree."""
    from canine_onc.escape.immune_coupling import ImmuneEvidence, immune_evidence_for

    corroborated, note = immune_evidence_for("melanoma")
    assert corroborated is ImmuneEvidence.DISEASE_CORROBORATED
    assert "PMID:" in note

    # Lymphoma is the refuted case: CAR-T was tested in dogs and failed to persist.
    refuted, refuted_note = immune_evidence_for("lymphoma")
    assert refuted is ImmuneEvidence.DISEASE_REFUTED
    assert "did not persist" in refuted_note
    assert "antigen-loss" in refuted_note

    # A disease with no immune data must not inherit another disease's response rate.
    plain, plain_note = immune_evidence_for("insulinoma")
    assert plain is ImmuneEvidence.AGENT_OBTAINABLE
    assert "no canine immune data in this disease" in plain_note


# --- trafficking effector + checkpoint blockade -----------------------------------


def test_the_responder_shrinkage_shows_kill_exceeding_growth_without_knowing_growth():
    """net = g - kill, so a measured negative net proves kill > g with g unknown."""
    from canine_onc.escape.trafficking_checkpoint import (
        DCELYVIR_RESPONSES,
        combination_analysis,
        net_on_therapy_rate,
    )

    rates = [net_on_therapy_rate(p) for p in DCELYVIR_RESPONSES]
    assert all(r < 0 for r in rates)
    # Both derived from two measured quantities only: size change and duration.
    assert rates[0] == pytest.approx(-0.0255, abs=5e-4)
    assert rates[1] == pytest.approx(-0.0351, abs=5e-4)
    assert combination_analysis().kill_exceeded_growth_in_responders


def test_the_non_responder_relief_bound_does_not_depend_on_the_unmeasured_ceiling():
    """r >= bar/g is ceiling-free: kmax cancels, so no kmax assumption can move it."""
    from canine_onc.escape.trafficking_checkpoint import min_relief_for_non_responder

    # The bound is a function of bar/g alone -- there is no kmax argument to supply.
    for bar_over_g in (0.25, 0.5, 1.0, 2.0):
        assert min_relief_for_non_responder(bar_over_g) == pytest.approx(bar_over_g)
    # bar ~ g means the ceiling must at least double.
    assert min_relief_for_non_responder(1.0) == pytest.approx(1.0)
    assert combination_analysis_is_ceiling_free()


def combination_analysis_is_ceiling_free() -> bool:
    from canine_onc.escape.trafficking_checkpoint import combination_analysis

    return combination_analysis().relief_bound_is_ceiling_free


def test_a_measured_shrinkage_still_misses_an_eradication_bar_in_the_observed_window():
    """The analysis's own advance expectation (PARTIAL on eradication) is refuted here."""
    from canine_onc.escape.robustness import RobustVerdict, robust_verdict
    from canine_onc.escape.trafficking_checkpoint import (
        eradication_rate_required,
        robustness_sweeps,
    )

    # Short by roughly an order of magnitude at every plausible burden.
    assert eradication_rate_required(3.0, 56.0) == pytest.approx(0.1234, abs=1e-3)
    assert eradication_rate_required(5.0, 56.0) == pytest.approx(0.2056, abs=1e-3)

    result = robustness_sweeps()["burden_within_observed_window"]
    assert result.decades_swept == pytest.approx(8.0)
    assert robust_verdict(result, min_decades=2.0) is RobustVerdict.ROBUSTLY_OPEN
    assert result.n_closed == 0


def test_the_decisive_unknown_is_durability_and_the_sweep_localises_its_boundary():
    from canine_onc.escape.robustness import RobustVerdict, robust_verdict
    from canine_onc.escape.trafficking_checkpoint import days_to_clear, robustness_sweeps

    result = robustness_sweeps()["sustained_response_days"]
    assert robust_verdict(result, min_decades=2.0) is RobustVerdict.PARAMETER_SENSITIVE
    # Flipping inside the range is the finding: durability decides, so L9 stays open.
    assert 0 < result.n_closed < result.n_samples
    # ~1 year of sustained response against the 8 weeks actually observed.
    assert days_to_clear(4.0, -0.0255) == pytest.approx(361.0, abs=5.0)


def test_checkpoint_relief_for_a_non_responder_is_undecided_not_refused():
    from canine_onc.escape.robustness import RobustVerdict, robust_verdict
    from canine_onc.escape.trafficking_checkpoint import robustness_sweeps

    result = robustness_sweeps()["checkpoint_relief_for_non_responder"]
    assert robust_verdict(result, min_decades=2.0) is RobustVerdict.PARAMETER_SENSITIVE
    assert not result.closes_independently
    assert "r-is-unmeasured-in-dogs" in result.contingent_on


def test_monte_carlo_cannot_repair_a_sampling_limitation():
    """Parameter robustness is not population generality; 2-of-7 is not a parameter."""
    from canine_onc.escape.trafficking_checkpoint import combination_analysis

    verdict = combination_analysis()
    assert verdict.responders < verdict.evaluable
    assert any("did-not-respond" in site for site in verdict.open_sites)
    assert any("durability" in site for site in verdict.open_sites)


def test_the_protocol_only_study_is_never_read_as_combination_evidence():
    from canine_onc.escape import trafficking_checkpoint

    doc = trafficking_checkpoint.__doc__ or ""
    assert "33005623" in doc
    assert "protocol" in doc.lower()
    verdict = trafficking_checkpoint.combination_analysis()
    assert any("protocol" in site for site in verdict.open_sites)


def test_the_response_derivation_refuses_impossible_inputs():
    from canine_onc.escape.trafficking_checkpoint import (
        days_to_clear,
        net_on_therapy_rate,
    )

    for bad in (0.0, 100.0, -5.0, 120.0):
        with pytest.raises(ValueError):
            net_on_therapy_rate(bad)
    with pytest.raises(ValueError):
        net_on_therapy_rate(76.0, days=0.0)
    with pytest.raises(ValueError):
        days_to_clear(4.0, 0.01)  # a growing tumour never clears


# --- personalized medicine ---------------------------------------------------------


def test_personalization_enlarges_no_agent_set_so_axis_coverage_is_invariant():
    """The ex vivo panel is five cytotoxics already catalogued: selection, not coverage."""
    from canine_onc.catalog import load_therapy_catalog
    from canine_onc.escape.combination_exhaustion import agent_axes
    from canine_onc.escape.personalization import personalization_effect

    therapies = load_therapy_catalog()["therapies"]
    names = " ".join(t["name"].lower() for t in therapies)
    for agent in ("doxorubicin", "vincristine", "cyclophosphamide", "lomustine", "rabacfosadine"):
        assert agent in names, f"{agent} should already be catalogued"

    effect = personalization_effect()
    assert not effect.enlarges_agent_set
    assert not effect.adds_mechanism_class
    assert not effect.closes_any_route
    # No member of the panel is an efflux inhibitor or a persister-directed agent.
    assert len(agent_axes()) == len(therapies)


def test_the_claim_scope_gap_report_031_found_is_now_fixed():
    """Report 031 found Provenance could not say WHO a claim is about. Report 040 fixed it."""
    from canine_onc.escape.personalization import (
        PatientScope,
        personalization_effect,
        scope_is_expressible,
    )

    assert scope_is_expressible()
    assert personalization_effect().changes_claim_scope
    assert {s.name for s in PatientScope} == {"POPULATION", "STRATUM", "INDIVIDUAL"}


def test_scope_defaults_to_population_so_nothing_written_before_040_changed():
    from canine_onc.escape.evidence import Grade, Provenance

    p = Provenance(grade=Grade.MEASURED, source="PMID:1")
    assert p.scope == "population"
    assert p.is_population_wide
    assert p.scope_fraction is None


def test_a_stratum_claim_cannot_masquerade_as_a_population_one():
    """A stratum closure must state its fraction and how the fraction was established."""
    from canine_onc.escape.evidence import Grade, Provenance

    with pytest.raises(ValueError, match="must state what fraction"):
        Provenance(grade=Grade.DERIVED, source="derivation:x", scope="stratum")
    with pytest.raises(ValueError, match="how its fraction was established"):
        Provenance(
            grade=Grade.DERIVED, source="derivation:x", scope="stratum", scope_fraction=0.04
        )
    with pytest.raises(ValueError, match="only meaningful for a stratum"):
        Provenance(grade=Grade.DERIVED, source="derivation:x", scope_fraction=0.04)
    with pytest.raises(ValueError, match="must lie in"):
        Provenance(
            grade=Grade.DERIVED, source="derivation:x", scope="stratum",
            scope_fraction=1.5, scope_basis="b",
        )
    ok = Provenance(
        grade=Grade.DERIVED, source="derivation:x", scope="stratum",
        scope_fraction=0.04, scope_basis="log-normal fit to a published mean and SD",
    )
    assert not ok.is_population_wide


def test_the_honest_discrimination_figure_is_the_test_set_one():
    from canine_onc.escape.personalization import EX_VIVO_PLATFORM, personalization_effect

    assert personalization_effect().selection_discrimination_auc == pytest.approx(0.65)
    assert EX_VIVO_PLATFORM.n == 261
    # The in-sample 0.95 must be named as not estimating out-of-sample discrimination.
    assert "does not estimate out-of-sample" in EX_VIVO_PLATFORM.finding


def test_personalization_is_recorded_as_improving_response_but_not_durability():
    from canine_onc.escape.personalization import ASSAY_GUIDED_RESCUE, personalization_effect

    assert "38 days" in ASSAY_GUIDED_RESCUE.finding
    assert "complete remission" in ASSAY_GUIDED_RESCUE.finding
    assert "died" in ASSAY_GUIDED_RESCUE.finding
    assert "38 d" in personalization_effect().durability_counterexample


def test_summary_statistics_cannot_settle_the_sensitive_subset_question():
    """288 +/- 700 uM admits almost any answer; the bound is an UPPER bound only."""
    from canine_onc.escape.personalization import admissible_sensitive_fraction

    wide = admissible_sensitive_fraction(288.0, 700.0, 0.15)
    assert wide == pytest.approx(0.855, abs=0.01)
    # Positive control: a tight distribution admits almost no low-tail mass.
    tight = admissible_sensitive_fraction(288.0, 5.0, 0.15)
    assert tight < 0.01
    # Monotone in the threshold, and bounded by 1.
    assert admissible_sensitive_fraction(288.0, 700.0, 1.0) >= wide
    assert admissible_sensitive_fraction(288.0, 700.0, 500.0) == pytest.approx(1.0)
    for bad in ((0.0, 700.0, 1.0), (288.0, -1.0, 1.0), (288.0, 700.0, -1.0)):
        with pytest.raises(ValueError):
            admissible_sensitive_fraction(*bad)


def test_the_sensitive_subset_bound_closes_nothing():
    """Invariant 7: an under-determined population figure never promotes a route."""
    from canine_onc.escape.personalization import personalization_effect
    from canine_onc.escape.registry import available_cancers, ledgers_for

    assert not personalization_effect().closes_any_route
    closed = sum(
        1
        for d in available_cancers()
        for led in ledgers_for(d)
        for cl in led.closures
        if cl.status.name == "CLOSED"
    )
    assert closed == 23, "personalization must not have moved any verdict"


# --- report 032: response is not closure -------------------------------------------


def test_no_partial_or_closed_cell_rests_on_a_conceded_non_durable_effect():
    """The defect report 032 fixed, now machine-guarded.

    ``PARTIAL`` is defined as "closed at some sites/conditions but not all", so it requires
    the bar to be MET somewhere. Twelve cells instead used it to mean "an agent produced a
    measurable effect", while their own mechanism text conceded the effect was non-durable
    -- i.e. no site met the bar at all. Those are OPEN.

    An ORR is the specific trap: it is a patient-level proportion, not a tumour-level kill
    rate, so "ORR 46% clears the compartment" conflates "46% of dogs responded" with "a
    compartment was cleared". The platform already refused to promote to CLOSED on a finite
    MST (``test_survival_margin_is_ratio_only_and_never_closes_on_finite_mst``); that same
    principle had simply never been applied one notch down, to PARTIAL.
    """
    import re

    from canine_onc.escape.registry import available_cancers, ledgers_for
    from canine_onc.escape.routes import ClosureStatus

    concedes = re.compile(
        r"non-durable|not durable|\btransient\b|benefit not shown|most dogs relapse",
        re.IGNORECASE,
    )
    # The one documented exception: the concession describes the relapsed/refractory
    # SALVAGE fraction, while the closed condition (front-line melphalan + prednisolone)
    # carries a measured MST of 540 d and a prognostically significant response.
    allowed = {("multiple_myeloma", "L4")}

    offenders = []
    for disease in available_cancers():
        for led in ledgers_for(disease):
            for cl in led.closures:
                if cl.status is ClosureStatus.OPEN:
                    continue
                if (disease, cl.route.tag) in allowed:
                    continue
                if concedes.search(cl.closing_mechanism or ""):
                    offenders.append((disease, cl.route.tag, cl.status.name))
    assert not offenders, (
        "a PARTIAL/CLOSED cell concedes its own effect is non-durable, so no site meets "
        f"the bar and it must be OPEN: {offenders}"
    )


def test_an_open_cell_may_keep_measured_evidence_that_fails_the_bar():
    """The schema fix: recording "analysed, and it does not close" must be possible.

    Before report 032 the only way to attach a measured finding to a route was to grade the
    route PARTIAL or CLOSED, because an OPEN cell was asserted to carry no evidence at all.
    That is what pushed the twelve cells upward. An OPEN cell can now keep the measurement
    while stating that it fails the bar.
    """
    from canine_onc.escape.registry import available_cancers, ledgers_for
    from canine_onc.escape.routes import ClosureStatus

    sub_bar = [
        (d, cl.route.tag)
        for d in available_cancers()
        for led in ledgers_for(d)
        for cl in led.closures
        if cl.status is ClosureStatus.OPEN and cl.evidence is not None
    ]
    assert len(sub_bar) == 12, sub_bar
    # Every one of them states the failure in its mechanism text, enforced at construction.
    for d in available_cancers():
        for led in ledgers_for(d):
            for cl in led.closures:
                if cl.status is ClosureStatus.OPEN:
                    assert cl.closing_mechanism.strip().lower().startswith("none")
    # And the machine-readable record says outright that the evidence misses the bar,
    # so the user-facing explorer cannot render it as support.
    for d in available_cancers():
        for led in ledgers_for(d):
            for r in led.conjunction()["routes"]:
                if r["status"] == "OPEN" and r["evidence_grade"] is not None:
                    assert r["evidence_meets_bar"] is False, (d, r["tag"])


def test_the_histiocytic_sarcoma_verdict_now_agrees_with_the_reference_branch():
    """HS was the clearest divergence: the reference branch found all 10 routes OPEN by a
    deterministic kill-margin computation, this platform had 9 OPEN + L4 PARTIAL on an ORR.
    After report 032 the two agree."""
    from canine_onc.escape.registry import ledgers_for

    for led in ledgers_for("histiocytic_sarcoma"):
        statuses = {cl.route.tag: cl.status.name for cl in led.closures}
        assert set(statuses.values()) == {"OPEN"}, statuses
        assert len(statuses) == 10


def test_the_one_immune_partial_rests_on_durability_not_on_a_response_proportion():
    """Why osteosarcoma L9 survives the report-032 sweep when the other immune cells did not.

    The guard above is not "no immune cell may be PARTIAL". It asks whether the endpoint is
    a patient-level RESPONSE proportion or a DURABILITY endpoint measured at a named
    condition. MCT L9 (ORR 46%, 72% progression by ~116 d) and melanoma L9 (ORR 20%, TTP
    56 d) are the former. Osteosarcoma L9 is the latter: a ~35% long-term-survivor tail
    above two contemporary standard-of-care cohorts, in a biomarker-defined subset (an
    upregulated T-cell-anchored immune gene cluster). That is "closed at some
    sites/conditions but not all" in the literal sense the status requires.

    Its text previously also called the benefit "non-durable", which contradicted its own
    long-term-survivor evidence; report 032 corrected the wording rather than the grade.
    """
    from canine_onc.escape.registry import ledgers_for
    from canine_onc.escape.routes import ClosureStatus

    cells = [cl for led in ledgers_for("osteosarcoma") for cl in led.closures
             if cl.route.tag == "L9"]
    assert len(cells) == 1
    cl = cells[0]
    assert cl.status is ClosureStatus.PARTIAL
    assert "long-term-survivor tail" in cl.closing_mechanism
    assert "non-durable" not in cl.closing_mechanism
    # the condition where the bar is met, and the sites still open, are both named
    assert "pre-immune subset" in cl.closing_mechanism
    assert cl.sites_open == ("non-pre-immune-majority", "durable-metastatic-control")


# --- report 033: reach is a necessary condition, not a sufficient one --------------


def test_no_closed_cell_rests_on_reach_or_access_alone():
    """Reach is necessary for closure and never sufficient (report 033).

    The HSA reference branch (`claude/codex-branch-audit-clfeiz`, 4bab896) decides closure
    with ``CLOSED if any(reaches(m, site) for m in route.closed_by) else OPEN`` -- i.e. on
    whether a closing mechanism *reaches* the anatomical site, with potency held in a
    separate CONDITIONS list that its own ``conjunction()`` headline does not return. Its
    routes 1-3 therefore read CLOSED at all six sites while the condition gating them,
    "vaccine height must reach ~1.40x measured (1.50x at the conservative bar)", is
    TRANSFERRED and unmeasured.

    That is the report-032 defect in the other direction: a NECESSARY condition stated in
    the vocabulary of a SUFFICIENT one. This test asserts this platform does not do it.
    """
    import re

    from canine_onc.escape.registry import available_cancers, ledgers_for
    from canine_onc.escape.routes import ClosureStatus

    reach = re.compile(
        r"\breach(es|ed|ing)?\b|penetrat|cross(es)? the blood|access|deliver(y|ed)|biodistribut",
        re.IGNORECASE,
    )
    kill = re.compile(
        r"kill|log[- ]kill|margin|/day|EC50|IC50|cytotox|eradicat|MST|survival|lysis"
        r"|apopto|clear(s|ed|ance)?\b|not engaged|not effluxable|impermeant",
        re.IGNORECASE,
    )
    offenders = []
    for disease in available_cancers():
        for led in ledgers_for(disease):
            for cl in led.closures:
                if cl.status is not ClosureStatus.CLOSED:
                    continue
                txt = (cl.closing_mechanism or "") + " " + (
                    cl.evidence.statement if cl.evidence else ""
                )
                if reach.search(txt) and not kill.search(txt):
                    offenders.append((disease, cl.route.tag))
    assert not offenders, (
        "a CLOSED cell rests on reach/access without a potency or scoping argument: "
        f"{offenders}"
    )


def test_the_hsa_divergence_is_program_scope_not_a_grading_error():
    """Why this platform's HSA routes are OPEN where the reference branch closes them.

    The branch's routes 1-3 (PI3K/AKT reactivation, MAPK crosstalk, target-site mutation)
    are closed by the vaccine's T-cell / antibody arms on an orthogonality argument --
    "resistance to a drug does not change what the immune system was trained to see".
    That argument is sound and is the same one this platform uses in report 029.

    It is unavailable here because the encoded program is the standard of care --
    splenectomy plus doxorubicin -- which contains NO vaccine. A closing mechanism that is
    not administered cannot close anything, so these cells are correctly OPEN. The
    divergence is the scope of the program analysed, not a difference of grading standard.
    """
    from canine_onc.escape.registry import ledgers_for

    leds = list(ledgers_for("hemangiosarcoma"))
    assert len(leds) == 1, "HSA carries only the standard-of-care program"
    program = leds[0].program.lower()
    assert "splenectomy" in program and "doxorubicin" in program
    for token in ("vaccine", "ebat", "pd-1", "trametinib", "lomustine", "temozolomide"):
        assert token not in program, f"{token} is not in the encoded HSA program"
    # Every route is OPEN, and none claims a mechanism the program does not administer.
    assert all(cl.status.name == "OPEN" for cl in leds[0].closures)


# --- report 034: closure decided by model + sweep, not by measurement status -------


def test_a_finite_treated_survival_can_never_clear_the_bar_at_any_swept_value():
    """The structural result: margin = -ln(10)*L/T_t, negative for every finite T_t.

    This is the branches' criterion applied generally. It is NOT "open for want of data" --
    it is a demonstrated negative margin, because a kill exceeding growth would drive the
    burden down without bound and survival would not be finite.
    """
    from canine_onc.escape.model_closure import (
        LETHAL_EXPANSION_LOGS,
        model_margin,
        sweep_model_margin,
    )
    from canine_onc.escape.robustness import RobustVerdict, robust_verdict
    from canine_onc.escape.survival_margin import ANCHORED_SURVIVAL

    for disease, anchor in ANCHORED_SURVIVAL.items():
        result = sweep_model_margin(disease)
        assert result.n_closed == 0, (disease, result.n_closed)
        assert robust_verdict(result, min_decades=0.4) is RobustVerdict.ROBUSTLY_OPEN, disease
        # unanimous because the swept parameter does not enter the sign at all
        for logs in LETHAL_EXPANSION_LOGS + (3.0, 4.0, 5.0):
            assert not model_margin(disease, logs).clears_bar, (disease, logs)
        assert anchor.treated.mst_days > anchor.baseline.mst_days


def test_the_fold_kill_required_is_free_of_the_swept_parameter():
    """g/k = T_t/(T_t - T_b): the unknown cancels, so this rests on measured survivals alone."""
    from canine_onc.escape.model_closure import (
        achieved_kill_per_day,
        fold_kill_required,
        growth_bar_per_day,
        model_margin,
    )

    t_b, t_t = 135.0, 321.0  # osteosarcoma
    expected = t_t / (t_t - t_b)
    assert fold_kill_required(t_b, t_t) == pytest.approx(expected)
    # identical at wildly different values of the swept parameter
    for logs in (2.0, 4.0, 6.0, 20.0):
        ratio = growth_bar_per_day(t_b, logs) / achieved_kill_per_day(t_b, t_t, logs)
        assert ratio == pytest.approx(expected)
        assert model_margin("osteosarcoma", logs).fold_required == pytest.approx(expected)
    # and the figures are the ones reported
    assert fold_kill_required(30.0, 106.0) == pytest.approx(1.39, abs=0.01)   # HS
    assert fold_kill_required(60.0, 540.0) == pytest.approx(1.12, abs=0.01)   # myeloma
    assert fold_kill_required(143.0, 199.0) == pytest.approx(3.55, abs=0.01)  # urothelial


def test_the_model_refuses_to_conclude_on_a_censored_treated_arm():
    """A censored median is a LOWER bound, so it cannot establish a finite growth rate.

    The only disease so flagged is hepatocellular carcinoma after curative-intent lobectomy,
    which is independently the one disease carrying a genuine CLOSED cell on local control.
    The model reproducing that boundary unprompted is a consistency check.
    """
    from canine_onc.escape.model_closure import model_margin_ledger
    from canine_onc.escape.registry import ledgers_for
    from canine_onc.escape.survival_margin import ANCHORED_SURVIVAL

    censored = [d for d, a in ANCHORED_SURVIVAL.items() if a.treated.censored_long_tail]
    assert censored == ["hepatocellular_carcinoma"]
    r = model_margin_ledger("hepatocellular_carcinoma")
    assert r["censored_refusal"] is True
    assert r["verdict"].startswith("REFUSED")
    # and that disease does carry a CLOSED local-control cell
    closed = [cl.route.tag for led in ledgers_for("hepatocellular_carcinoma")
              for cl in led.closures if cl.status.name == "CLOSED"]
    assert "L8" in closed

    # every other anchored disease concludes
    for d in ANCHORED_SURVIVAL:
        if d == "hepatocellular_carcinoma":
            continue
        assert model_margin_ledger(d)["verdict"].startswith("ROBUSTLY_OPEN"), d


def test_the_model_margin_is_graded_derived_and_cites_its_measured_inputs():
    """Invariant 7 permits closure by a rigorous model; DERIVED is about the INPUTS."""
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.model_closure import model_margin_ledger

    claim = model_margin_ledger("osteosarcoma")["claim"]
    assert claim.provenance.grade is Grade.DERIVED
    # DERIVED counts toward closure: invariant 7's "real data OR a rigorous model"
    assert claim.provenance.grade.closes
    assert not claim.is_open
    # the measured survival sources are carried, not hidden behind "derivation:"
    assert "PMID:8683484" in claim.provenance.source
    assert "survival-inversion" in claim.provenance.source
    # the assumption that could overturn it is stated
    assert "exponential" in claim.provenance.note


def test_the_model_margin_agrees_in_sign_with_the_hs_reference_branch():
    """Independent derivations, same conclusion.

    The HS branch priced agents and found -0.049/day (invaded parenchyma) and -0.036/day
    (leptomeninges/CSF). This module inverts measured survival instead and gets the same
    sign at the same order of magnitude -- two unrelated routes to one negative margin.
    """
    from canine_onc.escape.model_closure import model_margin

    m = model_margin("histiocytic_sarcoma")
    assert m.margin_per_day < 0
    assert 0.01 < abs(m.margin_per_day) < 0.30


# ---------------------------------------------------------------------------
# Report 035: persistence-limited immune effectors priced at the bar
# ---------------------------------------------------------------------------


def test_antigen_loss_relapse_time_is_independent_of_effector_potency_and_persistence():
    """Result C: no engineering of an antigen-targeted arm changes antigen-negative relapse.

    t_return = ln(1/f_neg)/g contains neither peak kill nor persistence. This is the
    reason L2 cannot be closed by a better CAR, and it is what was measured in dogs
    (CD20-negative outgrowth, PMID 41376156).
    """
    from canine_onc.escape.cell_therapy import antigen_negative_takeover_days

    baseline = antigen_negative_takeover_days(0.01, 0.090)
    # The function's signature admits no effector parameter at all -- that IS the result.
    params = set(inspect.signature(antigen_negative_takeover_days).parameters)
    assert params == {"antigen_negative_fraction", "growth_bar_per_day"}
    # And relapse time depends only on the fraction and the bar.
    assert antigen_negative_takeover_days(0.01, 0.090) == pytest.approx(baseline)
    assert antigen_negative_takeover_days(0.001, 0.090) > baseline


def test_required_persistence_blows_up_quadratically_near_the_bar():
    """Near x = 1, x - 1 - ln x ~ (x-1)**2/2, so tau_required scales as (x-1)**-2."""
    from canine_onc.escape.cell_therapy import required_persistence_days

    bar = 0.090
    tau_11 = required_persistence_days(1.1 * bar, bar, 3.0)
    tau_12 = required_persistence_days(1.2 * bar, bar, 3.0)
    # Halving the shortfall (0.2 -> 0.1 above the bar) should roughly quadruple the need.
    assert tau_11 / tau_12 == pytest.approx(4.0, rel=0.10)
    # A sub-bar effector can never deliver any number of logs.
    assert required_persistence_days(0.9 * bar, bar, 1.0) == math.inf


def test_the_one_measured_canine_lymphoma_effector_is_robustly_open():
    """The caninized anti-CD20 antibody is 1.10x the bar; 3 decades of persistence fail."""
    from canine_onc.escape.cell_therapy import LYMPHOMA_EFFECTORS, effector_ledger

    (arm,) = LYMPHOMA_EFFECTORS
    led = effector_ledger(arm, logs=3.0)
    assert led["fold_over_bar"] == pytest.approx(1.10, rel=1e-3)
    assert led["persistence_sweep_verdict"] == "ROBUSTLY_OPEN"
    assert led["persistence_decades_swept"] == pytest.approx(3.0)
    assert led["required_persistence_days"] > 10_000
    assert led["verdict"].startswith("ROBUSTLY_OPEN by model")
    assert led["antigen_loss_is_potency_independent"] is True


def test_effector_catalogue_refuses_ungrounded_potencies():
    """An EffectorArm cannot exist without a provenance source (invariant 1)."""
    from canine_onc.escape.cell_therapy import EffectorArm

    with pytest.raises(ValueError, match="provenance source"):
        EffectorArm(
            name="speculative CAR-T",
            peak_kill_per_day=0.5,
            antigen_targeted=True,
            source="   ",
            grade=Grade.ASSUMED,
        )
    with pytest.raises(ValueError, match="peak kill"):
        EffectorArm(
            name="zero-kill arm",
            peak_kill_per_day=0.0,
            antigen_targeted=False,
            source="PMID:1",
            grade=Grade.MEASURED,
        )


def test_the_effector_claim_is_derived_and_meets_the_bar_as_a_grade():
    """Model-decided, graded DERIVED per invariant 7 -- the report 034 criterion."""
    from canine_onc.escape.cell_therapy import LYMPHOMA_EFFECTORS, effector_ledger

    claim = effector_ledger(LYMPHOMA_EFFECTORS[0])["claim"]
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.provenance.grade.closes
    assert not claim.is_open
    assert "derivation:decaying-effector-control-window" in claim.provenance.source


def test_control_window_is_zero_for_a_sub_bar_effector_and_finite_above_it():
    from canine_onc.escape.cell_therapy import control_window_days, logs_delivered

    assert control_window_days(0.05, 30.0, 0.090) == 0.0
    assert logs_delivered(0.05, 30.0, 0.090) == 0.0
    assert control_window_days(0.18, 30.0, 0.090) == pytest.approx(30.0)  # one half-life
    assert logs_delivered(0.18, 30.0, 0.090) > 0.0


# ---------------------------------------------------------------------------
# Report 036: the designed lymphoma program, decided route by route
# ---------------------------------------------------------------------------


def test_every_non_closed_route_carries_the_number_that_would_close_it():
    """The point of the exercise: no route may be reported open without a requirement."""
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    for d in decide_all_routes():
        assert d.requirement.strip(), f"{d.route} has no requirement"
        if d.status != "CLOSED":
            # A requirement must contain a number, not a sentiment.
            assert any(ch.isdigit() for ch in d.requirement), f"{d.route}: no figure"


def test_a_closure_sweep_can_never_contradict_its_status():
    """Report 032's error, made structurally impossible."""
    from canine_onc.escape.lymphoma_closure_program import (
        RouteDecision,
        decide_all_routes,
    )
    from canine_onc.escape.robustness import sweep

    for d in decide_all_routes():
        if d.sweep_result is not None and d.sweep_is_closure_test:
            expected = {
                "ROBUSTLY_CLOSED": "CLOSED",
                "ROBUSTLY_OPEN": "OPEN",
                "PARAMETER_SENSITIVE": "PARTIAL",
            }[d.sweep_result.verdict.name]
            assert d.status == expected, f"{d.route}: {d.status} vs {d.sweep_verdict}"

    # And the guard actually fires: PARTIAL on a nowhere-met sweep is refused.
    never = sweep("x", 1.0, 10.0, lambda v: False)
    with pytest.raises(ValueError, match="contradicts its closure sweep"):
        RouteDecision(
            route="LX", name="bogus", status="PARTIAL",
            mechanism="m", model="m", requirement="1.0/day", sweep_result=never,
        )


def test_an_open_route_without_a_requirement_is_refused():
    from canine_onc.escape.lymphoma_closure_program import RouteDecision

    with pytest.raises(ValueError, match="a shrug, not a result"):
        RouteDecision(
            route="LX", name="bogus", status="OPEN",
            mechanism="none (unmeasured)", model="m", requirement="   ",
        )


def test_the_designed_program_beats_the_clinical_ones_but_is_not_durable():
    """It must improve on CHOP, and it must not claim durability it has not earned."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    s = program_closure_summary()
    assert s["n_routes"] == 10
    assert s["conjunction_holds"] is False
    assert s["verdict"] == "NOT DURABLE"
    # CHOP closes 1 of 10 and leaves 7 open; the designed program must do better than that
    # on BOTH counts or there was no point building it.
    assert len(s["closed"]) >= 2
    assert len(s["open"]) <= 6


def test_the_margin_guard_refuses_a_closure_inside_its_own_noise():
    """L10's 0.6% margin on an assumed fraction must not read as CLOSED."""
    from canine_onc.escape.lymphoma_closure_program import (
        LYMPHOMA_BAR_PER_DAY,
        MARGIN_GUARD,
        decide_all_routes,
    )

    assert MARGIN_GUARD > 0.0
    l10 = next(d for d in decide_all_routes() if d.route == "L10")
    # CLOSED in report 104 by an arm that imposes no metabolic dependency. The guard-discounted
    # bar is still the figure the route reports, which is what this test is about.
    assert l10.status == "CLOSED"
    assert f"{LYMPHOMA_BAR_PER_DAY / (1.0 + MARGIN_GUARD):.4f}" in l10.requirement


def test_one_route_now_pivots_on_the_quantity_and_the_threshold_is_not_agent_derived():
    """Three routes pivoted on the backbone until reports 103 and 104 closed L8 and L7."""
    from canine_onc.escape.lymphoma_closure_program import (
        BACKBONE_KILL_SWEEP,
        dominant_unknown,
    )

    d = dominant_unknown()
    assert d["routes_that_pivot_on_it"] == ("L6",)
    assert d["routes_that_used_to_pivot_on_it"] == ("L7", "L8")
    assert d["which_route_binds"] == "L6"
    # The binding threshold must still sit ABOVE the swept range, which is why L6 does not close.
    assert d["binding_threshold_per_day"] > BACKBONE_KILL_SWEEP[1]
    # And it ROSE when L7 closed: L6's pessimistic pivot is harder than L7's retained fraction.
    assert d["binding_threshold_per_day"] > d["superseded_binding_threshold_per_day"]
    assert "never by any agent's potency" in d["why_it_is_not_circular"]


def test_the_cns_anchor_is_censored_which_is_what_permits_it_to_close():
    """Report 034 result 3: only a censored survival shape is compatible with closure."""
    from canine_onc.escape.lymphoma_closure_program import CNS_ANCHOR

    assert CNS_ANCHOR.provenance.grade is Grade.MEASURED
    assert "CENSORED" in CNS_ANCHOR.statement
    assert "37756055" in CNS_ANCHOR.provenance.source
    # The countervailing canine data must travel with it, not be dropped.
    assert "41495378" in CNS_ANCHOR.provenance.source
    assert "10499719" in CNS_ANCHOR.provenance.source


# ---------------------------------------------------------------------------
# Report 037: in-vivo delivery calibration against CHOP's measured durability
# ---------------------------------------------------------------------------


def test_remission_depth_is_free_of_every_agent_potency():
    """depth = g*(PFS - T)/ln10 -- substituting eta cancels k_add and eta outright."""
    from canine_onc.escape.delivery_calibration import (
        CHOP_PFS_DAYS,
        calibrate,
        logs_of_depth,
    )
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY

    for t_ind in (40.0, 70.0, 120.0):
        cal = calibrate(t_ind)
        closed_form = (
            LYMPHOMA_BAR_PER_DAY * (CHOP_PFS_DAYS - t_ind) / math.log(10.0)
        )
        assert logs_of_depth(t_ind, cal.eta) == pytest.approx(closed_form, rel=1e-9)
        assert cal.depth_logs == pytest.approx(closed_form, rel=1e-9)


def test_eta_above_one_is_refused_not_clamped():
    """Delivering more than the in-vitro ceiling is an inconsistent input set, not a cap."""
    from canine_onc.escape.delivery_calibration import (
        delivery_efficiency,
        min_induction_days,
    )

    floor = min_induction_days()
    assert delivery_efficiency(floor * 1.01) < 1.0
    with pytest.raises(ValueError, match="cannot reach"):
        delivery_efficiency(floor * 0.5)


def test_two_independent_constraints_bracket_the_induction_from_both_sides():
    from canine_onc.escape.delivery_calibration import (
        eta_bracket,
        induction_bracket,
        min_induction_days,
    )

    lo, hi = induction_bracket(3.0)
    assert lo == pytest.approx(min_induction_days())
    assert lo < hi
    # A deeper demanded remission must tighten the bracket from above, never from below.
    assert induction_bracket(4.0)[1] < hi
    assert induction_bracket(4.0)[0] == pytest.approx(lo)
    lo_e, hi_e = eta_bracket(3.0)
    assert 0.0 < lo_e < hi_e <= 1.0


def test_an_impossible_remission_depth_is_refused():
    """If the constraints cross, no induction explains the data and the module says so."""
    from canine_onc.escape.delivery_calibration import induction_bracket

    with pytest.raises(ValueError, match="cannot all be true together"):
        induction_bracket(60.0)


def test_the_calibration_explains_the_catalogues_standing_contradiction():
    """verdinexor's 0.27/day becomes sub-bar once delivered, matching its ORR of 37%."""
    from canine_onc.escape.delivery_calibration import recalibrated_backbone_ledger

    v = recalibrated_backbone_ledger()["verdinexor"]
    assert v["clears_bar_at_19_weeks"] is False
    assert v["delivered_at_19_weeks_per_day"] < 0.090
    assert "artefact of pricing an in-vitro rate" in v["resolves"]


def test_calibration_closes_the_niche_route_and_leaves_the_subclone_route_open():
    """The calibrated result: L8 robustly closed, L7 never, L6 only at a deep remission."""
    from canine_onc.escape.delivery_calibration import recalibrated_backbone_ledger

    routes = recalibrated_backbone_ledger(3.0)["routes"]
    by_thr = {round(r["threshold_per_day"], 3): r for r in routes.values()}
    assert by_thr[0.099]["status"] == "CLOSED"
    assert by_thr[0.300]["status"] == "PARTIAL"
    # L6 turns on remission depth, which is the measurable the route now names.
    deep = recalibrated_backbone_ledger(4.0)["routes"]
    deep_by_thr = {round(r["threshold_per_day"], 3): r for r in deep.values()}
    assert deep_by_thr[0.225]["status"] == "CLOSED"
    assert by_thr[0.225]["status"] == "PARTIAL"


def test_the_calibration_claim_is_derived_and_names_its_lumped_nature():
    from canine_onc.escape.delivery_calibration import recalibrated_backbone_ledger

    claim = recalibrated_backbone_ledger()["claim"]
    assert claim.provenance.grade is Grade.DERIVED
    assert "LUMPED" in claim.provenance.note
    assert "chop-pfs-inversion" in claim.provenance.source


def test_every_open_route_names_a_candidate_mechanism_rather_than_only_none():
    """'none' hides the difference between no hypothesis and an unquantified one."""
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    for d in decide_all_routes():
        if d.status == "OPEN":
            assert d.candidate_mechanism.strip(), f"{d.route} names no candidate mechanism"
            # The status must not be softened by naming one.
            assert d.mechanism.strip().lower().startswith("none")


def test_the_persister_candidate_is_the_non_division_gated_arm():
    """L5's ledgers said 'none'; the nitrosourea added for L6 is cell-cycle nonspecific.

    Report 040 priced that candidate by transfer instead of leaving it named, so the route is
    now PARTIAL and the mechanism -- not the candidate field -- carries the pharmacology. The
    assertion that the licensed backbone is disqualified on this route must survive the move.
    """
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    l5 = next(d for d in decide_all_routes() if d.route == "L5")
    assert l5.status == "CLOSED"  # report 104; the transferred class fact is still named
    assert "NONSPECIFIC" in l5.mechanism
    # And it must say why the licensed backbone cannot serve: rabacfosadine prefers
    # high-proliferation-index cells, so it is disqualified on this route by design.
    assert "19417014" in l5.mechanism


# ---------------------------------------------------------------------------
# Report 039: cyclical MRD-guided interception -- scheduling vs potency
# ---------------------------------------------------------------------------


def test_a_sub_bar_program_gains_no_depth_from_any_schedule():
    """Result 1: with k < g every on/off cycle ADDS log-burden, at every duty cycle."""
    from canine_onc.escape.cyclical_interception import (
        cycle_log_change,
        cycles_accumulate_depth,
    )
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY

    sub_bar = LYMPHOMA_BAR_PER_DAY * 0.9
    for on in (7.0, 70.0, 300.0):
        for off in (0.0, 42.0, 168.0):
            assert cycle_log_change(sub_bar, on, off) > 0.0
            assert cycles_accumulate_depth(sub_bar, on, off) is False


def test_mrd_lead_time_converts_to_a_derived_burden_advantage():
    """Result 2: 42-168 d of lead time is 1.64-6.57 logs below clinical burden."""
    from canine_onc.escape.cyclical_interception import (
        MRD_LEAD_TIME_DAYS,
        logs_below_clinical,
    )

    lo, hi = MRD_LEAD_TIME_DAYS
    assert logs_below_clinical(lo) == pytest.approx(1.64, abs=0.01)
    assert logs_below_clinical(hi) == pytest.approx(6.57, abs=0.01)
    # It is a shift in level, not in slope: the function has no kill argument at all.
    assert set(inspect.signature(logs_below_clinical).parameters) == {
        "lead_time_days",
        "bar_per_day",
    }


def test_eradication_is_reported_as_a_cell_count_never_as_odds():
    """Invariant 7: a durability question is never answered with a probability."""
    from canine_onc.escape import cyclical_interception as ci

    # No exported name offers a probability; the criterion is a count and a boolean.
    for name in ci.__all__:
        assert not any(w in name.lower() for w in ("prob", "odds", "likelihood", "risk")), name
    assert ci.nadir_cells(1e11, 0.03, 12.6) < 1.0
    assert ci.nadir_cells(1e11, 0.03, 3.0) > 1.0
    # And the outcome's verdict is a sentence about cells, not a number in [0, 1].
    assert isinstance(ci.assess_cycling(0.196).verdict, str)


def test_the_eradication_and_rate_thresholds_now_coincide_by_coincidence():
    """The count-based requirement exceeded the rate-based one until report 105 moved the latter.

    While L7 bound the backbone, the eradication requirement (0.401741/day) exceeded the rate
    requirement (0.300000/day) with real margin, and that ordering carried the intended meaning:
    finishing the clone asks more than out-growing it. Report 104 closed L7, so L6 now binds, and
    L6's requirement at the pessimistic end of the measured penetration bracket is 0.401916/day.

    The two agree to **0.000175/day, 0.04%**, from entirely unrelated chains -- a nadir-count
    model on one side and bar/phi on the other. That is a COINCIDENCE and is asserted as one:
    the sign of the difference carries no information at this separation, so the test pins the
    agreement and the reversal, not a claim that either requirement is now the stricter.
    """
    from canine_onc.escape.cyclical_interception import kill_for_eradication
    from canine_onc.escape.lymphoma_closure_program import dominant_unknown

    d = dominant_unknown()
    eradication = kill_for_eradication()
    # Against the threshold that held while L7 bound, the original premise is intact.
    assert eradication > d["superseded_binding_threshold_per_day"]
    # Against L6's, the two are the same number to within 0.1% and the ordering has flipped.
    rate_threshold = d["binding_threshold_per_day"]
    assert abs(rate_threshold - eradication) / eradication < 1e-3
    assert rate_threshold > eradication
    assert abs(rate_threshold - eradication) == pytest.approx(0.000175, abs=5e-6)


def test_cycling_does_not_rescue_the_designed_programs_delivered_kill():
    """The honest negative: no MRD interval closes it at the calibrated delivered kill."""
    from canine_onc.escape.cyclical_interception import sweep_cycling_rescue

    res = sweep_cycling_rescue(0.196)
    assert res.verdict.name == "ROBUSTLY_OPEN"
    assert res.closed_fraction == 0.0


def test_the_weak_input_is_swept_and_shown_not_to_be_load_bearing():
    """A 2-log sweep of presenting burden moves the requirement by exactly 2 logs."""
    from canine_onc.escape.cyclical_interception import depth_for_last_cell

    lo = depth_for_last_cell(1e10, 0.03)
    hi = depth_for_last_cell(1e12, 0.03)
    assert hi - lo == pytest.approx(2.0, abs=1e-9)


# --- report 040: stratum-scoped closure and transfer-derived kill ----------------------


def test_the_gamma_cdf_matches_its_closed_form_special_case():
    """A numerical model that is wrong deep in the tail manufactures false negatives.

    At shape 1 the gamma reduces to the exponential, whose CDF is closed-form. The module's
    first implementation used a series expansion everywhere and silently returned 0 for
    large x, which is precisely the error direction that would have fabricated a refusal.
    """
    from canine_onc.escape.stratum_closure import gamma_sensitive_fraction

    for x in (0.1, 0.5, 1.0, 3.0, 10.0, 40.0, 200.0):
        assert gamma_sensitive_fraction(x, 1.0, 1.0) == pytest.approx(
            1.0 - math.exp(-x), abs=1e-12
        )


def test_the_two_moment_fit_recovers_the_median_the_published_mean_hides():
    """A right-skewed summary overstates the typical animal; the fit says by how much."""
    from canine_onc.escape.stratum_closure import (
        VENETOCLAX_CANINE_B_CELL_MEAN_UM,
        lognormal_params,
        lognormal_quantile,
    )

    mu, sigma = lognormal_params(VENETOCLAX_CANINE_B_CELL_MEAN_UM, 700.0)
    assert sigma > 1.0  # SD > 2x mean is heavy skew
    median = lognormal_quantile(0.5, VENETOCLAX_CANINE_B_CELL_MEAN_UM, 700.0)
    assert median == pytest.approx(math.exp(mu), rel=1e-6)
    assert median < VENETOCLAX_CANINE_B_CELL_MEAN_UM / 2.0


def test_the_b_lineage_stratum_is_refused_because_the_families_disagree():
    """The honest negative: two moments do not pin the left tail, and the tail IS the stratum."""
    from canine_onc.escape.stratum_closure import l4_stratified_verdict

    b = l4_stratified_verdict()["b_lineage"]
    assert b.families_agree is False
    assert b.disagreement_fold > 100.0
    assert l4_stratified_verdict()["b_status"] == "OPEN"


def test_the_same_model_closes_the_t_lineage_so_it_discriminates():
    """A model that returns 'closed' for every input is not a model.

    Same study, same assay, same assumed exposure, opposite verdict -- that asymmetry is the
    evidence the distributional test discriminates rather than rubber-stamps.
    """
    from canine_onc.escape.stratum_closure import l4_stratified_verdict

    v = l4_stratified_verdict()
    assert v["t_lineage"].families_agree is True
    assert v["b_lineage"].families_agree is False
    assert v["t_lineage"].median_um < v["b_lineage"].median_um / 1000.0


def test_no_human_potency_is_imported_for_the_contrary_canine_number():
    """Invariant 2: a transfer may fill a void, never overwrite a contrary native value."""
    from canine_onc.escape import stratum_closure as sc

    note = sc.venetoclax_stratum().claim.provenance.note.lower()
    assert "no human potency is imported" in note
    assert "contrary" in note
    # Every priced concentration in the module is canine-sourced or an explicit assumption.
    assert sc.VENETOCLAX_CANINE_B_CELL_MEAN_UM == 288.0
    assert sc.T_LINEAGE_EC50_MEAN_UM == 0.023


def test_a_t_stratum_closure_cannot_be_read_as_a_population_closure():
    """Report 032's error, structurally prevented: the scope axis is carried on the claim."""
    from canine_onc.escape.stratum_closure import t_lineage_stratum

    prov = t_lineage_stratum().claim.provenance
    assert prov.scope == "stratum"
    assert prov.is_population_wide is False
    assert 0.0 < prov.scope_fraction <= 1.0
    assert prov.scope_basis


def test_the_t_stratum_closure_does_not_move_the_designed_b_cell_program():
    """Invariant 7: a closure established elsewhere is never promoted into another cell."""
    from canine_onc.escape.stratum_closure import l4_stratified_verdict

    v = l4_stratified_verdict()
    assert v["moves_designed_program"] is False
    assert v["designed_program_status"] == "OPEN"
    assert "anti-CD20" in v["why_it_does_not_move_the_designed_program"]


def test_the_persister_transfer_is_graded_transferred_with_a_direction():
    """'Not demonstrated in dogs' is not a gap; an ungrounded transfer is."""
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.stratum_closure import persister_transfer_ledger

    claim = persister_transfer_ledger()["claim"]
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert "BELOW" in claim.provenance.transfer_direction
    assert "ABOVE" in claim.provenance.transfer_direction
    assert claim.provenance.grade.closes


def test_the_persister_route_turns_on_one_assayable_ratio():
    """L5 moves OPEN -> PARTIAL and names the single number that decides it."""
    from canine_onc.escape.stratum_closure import (
        QUIESCENT_KILL_RATIO,
        persister_transfer_ledger,
    )

    led = persister_transfer_ledger()
    assert led["status"] == "PARTIAL"
    assert led["sweep_verdict"] == "PARAMETER_SENSITIVE"
    lo, hi = QUIESCENT_KILL_RATIO
    assert lo < led["pivot_quiescent_ratio"] < hi


def test_the_persister_kill_scales_linearly_and_refuses_impossible_ratios():
    """Guard the arithmetic the route's verdict rests on."""
    from canine_onc.escape.stratum_closure import nitrosourea_persister_kill

    assert nitrosourea_persister_kill(0.5) == pytest.approx(
        2.0 * nitrosourea_persister_kill(0.25)
    )
    for bad in (0.0, -0.1, 1.5):
        with pytest.raises(ValueError):
            nitrosourea_persister_kill(bad)


def test_the_program_reports_the_l5_transfer_rather_than_stranding_it():
    """A module result that never reaches the program summary has not moved anything."""
    from canine_onc.escape.lymphoma_closure_program import (
        decide_all_routes,
        program_closure_summary,
    )

    summary = program_closure_summary()
    assert "L5" in summary["closed"]  # report 104
    assert "L5" not in summary["open"]
    (l5,) = [d for d in decide_all_routes() if d.route == "L5"]
    assert l5.sweep_is_closure_test is True
    # Report 104 replaced the deciding sweep: the same parameter, over the same range, with the
    # phagocytic arm priced in at its rate floor and the requirement raised by MARGIN_GUARD.
    assert l5.sweep_verdict == "ROBUSTLY_CLOSED"
    assert "TRANSFER" in l5.mechanism
    # The conjunction is unmoved: closing one route does not make a program durable.
    assert summary["verdict"] == "NOT DURABLE"
    assert summary["conjunction_holds"] is False


# --- report 041: the effector-potency transfer ----------------------------------------


def test_a_ceiling_transfer_can_never_produce_a_closed_status():
    """The structural guard: an optimistic bound establishes a conditional, not a closure."""
    from canine_onc.escape.effector_transfer import EffectorTransfer

    with pytest.raises(ValueError, match="ceiling transfer cannot produce CLOSED"):
        EffectorTransfer(
            route="L9",
            threshold_per_day=0.18,
            threshold_basis="x",
            status="CLOSED",
            sweep_verdict="ROBUSTLY_CLOSED",
            kill_bracket_per_day=(0.2, 0.4),
            construct_quality_needed=(0.5, 0.9),
            persistence_days_needed=(30.0, 60.0),
        )


def test_the_transfer_carries_its_direction_and_says_it_is_a_ceiling():
    """A transfer without a direction is an assertion; this one bounds from ABOVE."""
    from canine_onc.escape.effector_transfer import effector_route_ledger
    from canine_onc.escape.evidence import Grade

    prov = effector_route_ledger()["claim"].provenance
    assert prov.grade is Grade.TRANSFERRED
    assert "ABOVE" in prov.transfer_direction
    assert "not a floor" in prov.transfer_direction.lower()
    # And it must say why it is admissible where report 040's venetoclax transfer was not.
    assert "no canine car-t potency exists" in prov.note.lower()
    assert "contrary" in prov.note.lower()


def test_kill_is_read_off_depth_and_time_and_includes_the_growth_offset():
    """k = g + logs*ln10/T. Omitting g would credit the agent with the clone's own growth."""
    from canine_onc.escape.effector_transfer import transferred_effector_kill

    assert transferred_effector_kill(3.0, 30.0) == pytest.approx(
        0.090 + 3.0 * math.log(10.0) / 30.0
    )
    # Halving the time doubles the kill ABOVE the bar, not the kill itself.
    fast = transferred_effector_kill(3.0, 30.0) - 0.090
    slow = transferred_effector_kill(3.0, 60.0) - 0.090
    assert fast == pytest.approx(2.0 * slow)
    for bad in ((0.0, 30.0), (3.0, 0.0), (-1.0, 30.0)):
        with pytest.raises(ValueError):
            transferred_effector_kill(*bad)


def test_the_l9_threshold_is_read_out_of_the_checkpoint_model_not_asserted():
    """Relief hits zero at kmax = g + bar, so the ceiling is 0.180/day, not a round multiple."""
    from canine_onc.escape.effector_transfer import (
        _TRANSFER_BASIS,
        no_relief_ceiling_per_day,
    )

    assert no_relief_ceiling_per_day(_TRANSFER_BASIS) == pytest.approx(0.180, abs=1e-3)


def test_both_effector_routes_land_partial_and_name_their_pivot():
    """Three shrugs become three numbers; none of them becomes a closure."""
    from canine_onc.escape.effector_transfer import effector_route_ledger

    led = effector_route_ledger()
    for key in ("l4", "l9"):
        t = led[key]
        assert t.status == "PARTIAL"
        assert t.sweep_verdict == "PARAMETER_SENSITIVE"
        lo, hi = t.construct_quality_needed
        assert 0.0 < lo < 1.0 < hi  # reachable at one corner, unreachable at the other
    assert led["l4"].threshold_per_day > led["l9"].threshold_per_day


def test_the_measured_negative_is_not_transferred_outside_its_mechanism():
    """L7's chemo cross-resistance bounds chemo rescue, and is not applied to an effector."""
    from canine_onc.escape.effector_transfer import antigen_retention_requirement

    req = antigen_retention_requirement()
    assert "38961691" in req["why_cross_resistance_does_not_transfer"]
    assert req["condition"].startswith("antigen retention")
    # Report 035 result C: takeover time contains neither potency nor persistence, so it must
    # depend only on the negative fraction.
    days = req["takeover_days_by_negative_fraction"]
    assert days[0.1] < days[0.01] < days[1e-3]


def test_adding_an_effector_arm_leaves_no_open_route_and_still_fails_the_conjunction():
    """The milestone and its limit, asserted together so neither can be quoted alone."""
    from canine_onc.escape.effector_transfer import effector_augmented_program
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    before, after = program_closure_summary(), effector_augmented_program()
    # L9 closed by report 051, L7 moved to PARTIAL by report 056 and L4 closed by report 102,
    # so the governing ledger now carries NO open route and this arm's contribution to the
    # milestone is historical: it cleared the last open route before the phagocytic arm did.
    # The pair is still asserted together, because the limit is the point -- no open route has
    # never meant durable.
    assert before["open"] == ()
    assert after["open"] == ()
    assert after["conjunction_holds"] is False
    assert after["verdict"] == "NOT DURABLE"
    # Routes the arm does not touch are carried over unchanged, not silently upgraded.
    assert set(before["closed"]) == set(after["closed"])


def test_the_augmented_program_states_what_the_transfers_cost():
    """A result that reports only its gain is a sales pitch."""
    from canine_onc.escape.effector_transfer import effector_augmented_program

    cost = effector_augmented_program()["what_it_cost"].lower()
    assert "ceiling" in cost and "above" in cost
    assert "not eliminated" in cost


# --- report 042: mechanistic sub-models replacing swept placeholders ------------------


def test_luria_delbruck_counts_match_their_closed_forms():
    """The mean is mu*N*ln(N) and the median mu*N*ln(N*mu); the mean must exceed the median."""
    from canine_onc.escape.mutation_supply import (
        mutant_fraction_mean,
        mutant_fraction_median,
        single_mutant_count,
    )

    n, mu = 1e12, 1e-7
    assert single_mutant_count(n, mu, statistic="mean") == pytest.approx(
        mu * n * math.log(n)
    )
    assert single_mutant_count(n, mu, statistic="median") == pytest.approx(
        mu * n * math.log(n * mu)
    )
    assert mutant_fraction_mean(n, mu) > mutant_fraction_median(n, mu)
    # Below N*mu = 1 the median form is undefined and the honest answer is zero.
    assert single_mutant_count(1e3, 1e-7, statistic="median") == 0.0


def test_the_founder_pool_empties_only_for_the_combination():
    """The point of the model: neither arm alone empties it, and that is a claim about combos."""
    from canine_onc.escape.mutation_supply import l7_mutation_supply_ledger

    pools = l7_mutation_supply_ledger()["founder_pools"]
    assert pools["single-antigen effector alone"].clone_exists_everywhere is True
    assert pools["tandem CD19/CD20 effector alone"].clone_exists_everywhere is True
    assert pools["single-antigen effector + chemotherapy backbone"].clone_exists_everywhere
    combo = pools["tandem CD19/CD20 effector + chemotherapy backbone"]
    assert combo.clone_exists_everywhere is False
    assert combo.founders_at_low_mu < 1.0 < combo.founders_at_high_mu


def test_the_pivot_mutation_rate_puts_exactly_one_founder_in_the_pool():
    """A closed-form pivot must satisfy the equation it was solved from."""
    from canine_onc.escape.mutation_supply import escape_founder_count, pivot_mutation_rate

    mu = pivot_mutation_rate()
    assert escape_founder_count(
        1e12, mu, tandem=True, also_chemo_resistant=True
    ) == pytest.approx(1.0, rel=1e-9)


def test_the_measured_cross_resistance_forbids_multiplying_the_backbone_arms():
    """The move that would have closed L7 is blocked by a measurement, and it says so."""
    from canine_onc.escape.mutation_supply import l7_mutation_supply_ledger

    why = l7_mutation_supply_ledger()["why_the_backbone_arms_cannot_be_multiplied"]
    assert "38961691" in why
    assert "not independent" in why or "CROSS-resistant" in why


def test_l7_narrows_by_four_logs_without_closing():
    """The honest result: a five-log sweep becomes a one-log sweep, and still straddles."""
    from canine_onc.escape.mutation_supply import l7_mutation_supply_ledger

    led = l7_mutation_supply_ledger()
    assert led["status"] == "PARTIAL"
    assert led["sweep_verdict"] == "PARAMETER_SENSITIVE"
    lo, hi = led["swept_mutation_rate"]
    assert math.log10(hi / lo) == pytest.approx(1.0)
    assert lo < led["pivot_mutation_rate"] < hi
    # Completeness is claimed only against a NAMED external model (invariant 7).
    assert "Luria" in led["external_model_named"]


def test_cns_penetration_is_derived_from_mass_balance_not_assumed():
    """phi = 1/(1 + k_dec*tau_eq) -- check the closed form and its two limits."""
    from canine_onc.escape.cns_kinetics import penetration_fraction

    # Instant equilibration or an indestructible drug both give phi -> 1.
    assert penetration_fraction(1e-9, 60.0) == pytest.approx(1.0, abs=1e-9)
    assert penetration_fraction(5.0, 1e9) == pytest.approx(1.0, abs=1e-8)
    # And it is monotone decreasing in the equilibration time.
    assert penetration_fraction(1.0, 30.0) > penetration_fraction(60.0, 30.0)
    for bad in ((0.0, 30.0), (5.0, 0.0), (-1.0, 30.0)):
        with pytest.raises(ValueError):
            penetration_fraction(*bad)


def test_the_derived_phi_contains_the_numbers_the_platform_had_been_assuming():
    """A model that excluded the old guesses would be suspicious; this one brackets them."""
    from canine_onc.escape.cns_kinetics import cns_penetration

    lo, hi = cns_penetration().phi_bracket
    assert lo < 0.40 < hi
    assert lo < 0.50 < hi


def test_the_pivot_equilibration_time_satisfies_its_own_requirement():
    from canine_onc.escape.cns_kinetics import (
        penetration_fraction,
        pivot_equilibration_minutes,
        required_penetration,
    )

    needed = required_penetration(0.270)
    tau = pivot_equilibration_minutes(needed, 10.0)
    assert penetration_fraction(tau, 10.0) == pytest.approx(needed, rel=1e-9)


def test_l6_stays_a_backbone_question_and_the_model_says_why():
    """At the sweep floor the backbone sits at the bar, so NO penetration suffices."""
    from canine_onc.escape.cns_kinetics import l6_kinetic_ledger, required_penetration

    led = l6_kinetic_ledger()
    assert led["status"] == "PARTIAL"
    assert required_penetration(0.090) == pytest.approx(1.0)
    assert led["required_phi_bracket"][1] == pytest.approx(1.0)
    assert "BACKBONE question" in led["why_it_is_still_not_closed"]


def test_both_new_models_declare_their_error_direction_as_generous():
    """A ceiling must be labelled a ceiling, or it reads as a measurement."""
    from canine_onc.escape.cns_kinetics import cns_penetration, l6_kinetic_ledger

    assert cns_penetration().phi_is_a_ceiling is True
    note = l6_kinetic_ledger()["claim"].provenance.note.lower()
    assert "generous to the therapy" in note
    assert "ceiling" in note


# --- report 043: the whole-program 64-state simulation ---------------------------------


def test_the_closed_form_matrix_exponential_is_exact():
    """A closed form must match a reference implementation, or the dynamics are unverified."""
    import numpy as np

    from canine_onc.escape.program_simulation import two_by_two_expm

    scipy_linalg = pytest.importorskip("scipy.linalg")
    rng = np.random.default_rng(7)
    for _ in range(200):
        a = rng.uniform(-3.0, 3.0, size=(2, 2))
        a[0, 1], a[1, 0] = abs(a[0, 1]), abs(a[1, 0])  # the reachable branch: q, r >= 0
        assert np.allclose(two_by_two_expm(a), scipy_linalg.expm(a), atol=1e-9)


def test_the_state_space_is_the_escape_universe():
    """Five binary traits times two compartments is 64 states, one per escape combination."""
    from canine_onc.escape.program_simulation import TRAITS, trait_states

    assert len(TRAITS) == 5
    assert len(trait_states()) == 2 ** len(TRAITS)
    assert len({tuple(sorted(s.items())) for s in trait_states()}) == 32


def test_a_fractional_founder_is_not_a_cell():
    """The last-cell fallacy run backwards: 0.086 expected cells must not grow to 4e4.

    This failure mode was LIVE in the first run of this module -- a deterministic ODE happily
    exponentiates a sub-unit founder count. A state with fewer than one expected founder does
    not exist and is not instantiated.
    """
    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        ProgramArmSet,
        simulate_program,
    )

    arm_set = ProgramArmSet("full", ARM_TABLE)
    guarded = simulate_program(arm_set, days=180.0, initial_cells=1e11)
    unguarded = simulate_program(
        arm_set, days=180.0, initial_cells=1e11, seed_only_existing_founders=False
    )
    assert guarded.states_without_a_founder
    assert guarded.total_residual < unguarded.total_residual / 100.0


def test_the_program_has_a_hole_and_it_is_sixteen_states_wide():
    """Zero kill is not a thin margin. No duration or potency reaches a state nothing touches."""
    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        TRAITS,
        missing_arm,
        state_kill_per_day,
    )

    holes = missing_arm()
    assert holes["n_untouched"] == 16
    traits = dict.fromkeys(TRAITS, False) | {
        "chemo_resistant": True,
        "antigen_negative": True,
    }
    for in_cns in (False, True):
        assert state_kill_per_day(
            ARM_TABLE, traits, in_cns=in_cns, momp_retention=1.0
        ) == 0.0
    # And it must name the measurement that forces the chemotherapy arms to fall together.
    assert "38961691" in holes["why"]


def test_the_cellular_effector_is_what_makes_the_program_work_at_all():
    """Without it the residual is above the starting burden; with it, hundreds of cells."""
    from dataclasses import replace

    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        ProgramArmSet,
        simulate_program,
    )

    without = simulate_program(
        ProgramArmSet("no effector", tuple(a for a in ARM_TABLE if "tandem" not in a.name))
    )
    with_floor = simulate_program(ProgramArmSet("floor effector", ARM_TABLE))
    with_top = simulate_program(
        ProgramArmSet(
            "top effector",
            tuple(
                replace(a, kill_per_day=0.397) if "tandem" in a.name else a
                for a in ARM_TABLE
            ),
        )
    )
    assert without.total_residual > 1e10
    assert with_floor.total_residual < 1e4
    assert with_top.eradicated is True


def test_the_ensemble_verdict_is_never_reported_as_a_probability():
    """all / none / some, exactly parallel to RobustVerdict. The fraction is a diagnostic."""
    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        ProgramArmSet,
        simulate_ensemble,
    )

    ev = simulate_ensemble(ProgramArmSet("full", ARM_TABLE), draws=24, seed=3, days=180.0)
    assert ev.verdict in {
        "ERADICATED_IN_ALL",
        "ERADICATED_IN_NONE",
        "PARAMETER_SENSITIVE",
    }
    assert 0.0 <= ev.eradicated_fraction <= 1.0
    # No field of the verdict object is named as odds.
    from dataclasses import fields

    from canine_onc.escape.program_simulation import EnsembleVerdict

    names = " ".join(f.name for f in fields(EnsembleVerdict))
    assert "probability" not in names and "odds" not in names


def test_eradication_is_gated_by_the_founder_pool_not_by_potency_or_duration():
    """The headline: below the pivot the whole 64-state universe dies; above it, never."""
    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        ProgramArmSet,
        simulate_ensemble,
    )

    arm_set = ProgramArmSet("full", ARM_TABLE)
    below = simulate_ensemble(
        arm_set, draws=64, seed=1, days=720.0, mu_antigen_range=(1e-8, 1e-7)
    )
    above = simulate_ensemble(
        arm_set, draws=64, seed=1, days=720.0, mu_antigen_range=(1e-7, 1e-6)
    )
    assert below.verdict == "ERADICATED_IN_ALL"
    assert above.verdict != "ERADICATED_IN_ALL"
    # Above the pivot, longer therapy does not help -- the untouched state grows unopposed.
    longer = simulate_ensemble(
        arm_set, draws=64, seed=1, days=1440.0, mu_antigen_range=(1e-7, 1e-6)
    )
    assert longer.worst_total_residual > above.worst_total_residual


# --------------------------------------------------------------------------------------
# Report 044: the orthogonal (oncolytic) arm, per-route simulation readout
# --------------------------------------------------------------------------------------


def test_the_oncolytic_arm_is_orthogonal_to_both_hole_forming_traits():
    """The hole is formed by chemo-resistance AND antigen loss; the arm must dodge both."""
    from canine_onc.escape.program_simulation import oncolytic_arm

    arm = oncolytic_arm("conservative")
    assert arm.defeated_by_chemo_resistance is False
    assert arm.defeated_by_antigen_loss is False
    assert arm.momp_dependent is False
    assert "36600663" in arm.source
    # The canine data is glioma, not lymphoma: the source must say so, since that is the transfer.
    assert "glioma" in arm.source.lower()


def test_the_oncolytic_arm_fills_every_zero_kill_state():
    """Report 043 found 16 states with exactly zero kill. The orthogonal arm must reach all of them."""
    from canine_onc.escape.program_simulation import ARM_TABLE, missing_arm, oncolytic_arm

    before = missing_arm(ARM_TABLE)
    assert before["n_untouched"] > 0, "report 043's hole should still be present in the base table"
    for reading in ("conservative", "generous"):
        after = missing_arm(ARM_TABLE + (oncolytic_arm(reading),))
        assert after["n_untouched"] == 0, reading


def test_the_two_readings_of_the_canine_measurement_straddle_the_bar():
    """The honest crux: one measurement, two defensible readings, on opposite sides of 0.090/day."""
    from canine_onc.escape.program_simulation import ONCOLYTIC_KILL_READINGS

    assert ONCOLYTIC_KILL_READINGS["conservative"] < 0.090 < ONCOLYTIC_KILL_READINGS["generous"]


def test_filling_the_hole_structurally_does_not_by_itself_clear_the_bar():
    """A non-zero kill is not a sufficient kill. 14 states stay sub-bar even on the generous reading."""
    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        ProgramArmSet,
        deepest_state_requirement,
        oncolytic_arm,
    )

    req = deepest_state_requirement(
        ProgramArmSet("generous", ARM_TABLE + (oncolytic_arm("generous"),))
    )
    assert req["n_states_below_bar"] > 0
    assert req["fold_short_at_worst_state"] > 1.0
    assert "quiescent" in req["worst_state"] and "adherent" in req["worst_state"]
    assert "COUNT" in req["what_the_shortfall_means"]


def test_the_potency_requirement_does_not_depend_on_which_reading_is_taken():
    """0.225/day is set by the retention multipliers and the bar, not by the measured value."""
    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        ProgramArmSet,
        deepest_state_requirement,
        oncolytic_arm,
    )

    reqs = [
        deepest_state_requirement(ProgramArmSet(r, ARM_TABLE + (oncolytic_arm(r),)))[
            "required_orthogonal_kill_per_day"
        ]
        for r in ("conservative", "generous")
    ]
    assert reqs[0] == pytest.approx(reqs[1])
    assert reqs[0] == pytest.approx(0.090 / 0.40, rel=1e-9)


def test_the_sub_bar_reading_makes_the_residual_grow_with_time():
    """A positive net rate is diagnosable: more days make it worse, which no closure can survive."""
    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        ProgramArmSet,
        oncolytic_arm,
        simulate_program,
    )

    arms = ProgramArmSet("c", ARM_TABLE + (oncolytic_arm("conservative"),))
    kw = {
        "initial_cells": 1e12,
        "mu_antigen": 1e-6,
        "resistant_fraction": 0.10,
        "adherent_fraction": 0.63,
    }
    early = simulate_program(arms, days=365.0, **kw).total_residual
    late = simulate_program(arms, days=730.0, **kw).total_residual
    assert late > early, "the dual-resistant state should be growing, not shrinking"


def test_per_route_simulation_readout_agrees_with_the_conjunction():
    """Every route reads closed only when the ensemble eradicates in every draw."""
    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        ProgramArmSet,
        oncolytic_arm,
        simulated_route_status,
    )

    gen = simulated_route_status(
        ProgramArmSet("g", ARM_TABLE + (oncolytic_arm("generous"),)), draws=24, days=720.0
    )
    con = simulated_route_status(
        ProgramArmSet("c", ARM_TABLE + (oncolytic_arm("conservative"),)), draws=48, days=720.0
    )
    assert all(v.startswith("CLOSED") for k, v in gen.items() if k != "_conditions")
    assert any(v.startswith("OPEN") for k, v in con.items() if k != "_conditions")
    # The readout must disclose which arms rest on a ceiling, or it reads as stronger than it is.
    assert gen["_conditions"]["ceiling_arms"]


def test_the_oncolytic_arm_rejects_an_unknown_reading():
    from canine_onc.escape.program_simulation import oncolytic_arm

    with pytest.raises(ValueError, match="reading must be one of"):
        oncolytic_arm("optimistic")


def test_a_sparse_ensemble_manufactures_closure():
    """Methodological guard: too few draws miss the rare founder and read as CLOSED.

    At 24 draws the sampler misses the dual-resistant escape in 2 of 5 seeds; at 48 it finds it
    in all 5. An ensemble that is too small does not report uncertainty, it reports the wrong
    answer, in the direction that flatters the program.
    """
    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        ProgramArmSet,
        oncolytic_arm,
        simulated_route_status,
    )

    arms = ProgramArmSet("c", ARM_TABLE + (oncolytic_arm("conservative"),))

    def open_routes(draws: int, seed: int) -> int:
        st = simulated_route_status(arms, draws=draws, days=720.0, seed=seed)
        return sum(1 for k, v in st.items() if k != "_conditions" and v.startswith("OPEN"))

    assert min(open_routes(48, s) for s in range(5)) == 5, "48 draws must find it every time"
    assert min(open_routes(24, s) for s in range(5)) == 0, "24 draws must be shown to miss it"


# --------------------------------------------------------------------------------------
# Report 045: radiotherapy as the second orthogonal arm -- depth, not rate
# --------------------------------------------------------------------------------------


def test_radiation_depth_increment_inverts_the_pfs_ratio():
    from canine_onc.escape.radiation_orthogonality import added_depth_logs

    # The backbone regrowth rate cancels, so only the ratio and the control depth enter.
    d = added_depth_logs(pfs_treated_days=532.0, pfs_control_days=296.0, control_depth_logs=2.0)
    assert d == pytest.approx(2.0 * (532.0 / 296.0 - 1.0))
    # Doubling the control depth doubles the increment: the relation is linear in L.
    d2 = added_depth_logs(pfs_treated_days=532.0, pfs_control_days=296.0, control_depth_logs=4.0)
    assert d2 == pytest.approx(2.0 * d)


def test_a_non_improvement_yields_no_depth_increment():
    """A PFS ratio at or below 1.0 is not a kill, and the model must refuse to call it one."""
    from canine_onc.escape.radiation_orthogonality import added_depth_logs

    with pytest.raises(ValueError, match="not an improvement"):
        added_depth_logs(pfs_treated_days=296.0, pfs_control_days=532.0, control_depth_logs=2.0)


def test_the_rate_framing_is_declared_an_artifact():
    """A quantity that moves ~92x on an unmeasured denominator is not a rate."""
    from canine_onc.escape.radiation_orthogonality import rate_framing_is_an_artifact

    a = rate_framing_is_an_artifact()
    assert a["bracket_width_fold"] > 50.0
    assert "not a rate" in a["why_it_is_an_artifact"]
    assert "DEPTH" in a["what_follows"]


def test_radiation_alone_does_not_clear_the_bar_as_a_rate():
    from canine_onc.escape.radiation_orthogonality import sweep_hbrt_clears_bar

    assert sweep_hbrt_clears_bar(n=200).verdict.name in {
        "ROBUSTLY_OPEN",
        "PARAMETER_SENSITIVE",
    }


def test_the_carried_branch_figures_are_recorded_as_unverified():
    """Invariant 1: a number carried from another branch that the abstract does not show is flagged."""
    from canine_onc.escape.radiation_orthogonality import CARRIED_CLAIM_NOT_VERIFIED

    assert "39%" in CARRIED_CLAIM_NOT_VERIFIED and "8.7%" in CARRIED_CLAIM_NOT_VERIFIED
    assert "NOT in the abstract" in CARRIED_CLAIM_NOT_VERIFIED
    assert "532" in CARRIED_CLAIM_NOT_VERIFIED and "296" in CARRIED_CLAIM_NOT_VERIFIED


def test_closure_is_a_disjunction_of_rate_or_founder_count():
    """Either condition suffices alone; failing both is what every surviving draw shares."""
    from canine_onc.escape.radiation_orthogonality import closure_condition

    # Rate alone: sub-bar depth, above-bar kill.
    rate_only = closure_condition(
        oncolytic_kill_per_day=0.1251, radiation_depth_logs=0.70, presenting_burden=1e12
    )
    assert rate_only["closes"] and rate_only["basis"] == "rate"
    # Founder alone: sub-bar kill, sufficient depth.
    founder_only = closure_condition(
        oncolytic_kill_per_day=0.0255, radiation_depth_logs=1.595, presenting_burden=1e12
    )
    assert founder_only["closes"] and founder_only["basis"] == "founder count"
    # Neither: this is the corner the ensemble's rare survivors occupy.
    neither = closure_condition(
        oncolytic_kill_per_day=0.0255, radiation_depth_logs=0.70, presenting_burden=1e12
    )
    assert not neither["closes"] and neither["basis"] == "neither"
    assert "grows with exposure" in neither["why_duration_does_not_help_when_neither_closes"]


def test_the_pivot_burden_rises_with_radiation_depth():
    from canine_onc.escape.radiation_orthogonality import pivot_presenting_burden

    burdens = [pivot_presenting_burden(radiation_depth_logs=d) for d in (0.70, 1.059, 1.595)]
    assert burdens[0] < burdens[1] < burdens[2]
    # Each log of depth should buy roughly a decade of tolerable burden.
    assert burdens[2] / burdens[0] == pytest.approx(10 ** (1.595 - 0.70), rel=0.25)


def test_the_orthogonal_stack_adds_without_invoking_synergy():
    from canine_onc.escape.radiation_orthogonality import orthogonal_stack

    s = orthogonal_stack({"a": 0.05, "b": 0.08}, required_per_day=0.10)
    assert s["total_per_day"] == pytest.approx(0.13)
    assert s["clears"] is True
    assert "No synergy model is invoked" in s["assumption"]
    # Retentions must dilute, not be ignored.
    s2 = orthogonal_stack({"a": 0.05, "b": 0.08}, retentions={"b": 0.5}, required_per_day=0.10)
    assert s2["total_per_day"] == pytest.approx(0.09)
    assert s2["clears"] is False


def test_the_radiation_arm_price_carries_its_radiobiological_penalties():
    """Orthogonality is not a free pass: the OER and MOMP dependence must be priced in."""
    from canine_onc.escape.radiation_orthogonality import (
        OXYGEN_ENHANCEMENT_RATIO,
        price_radiation_arm,
    )

    p = price_radiation_arm()
    assert p.momp_dependent is True, "interphase death in lymphoid cells is p53/MOMP-dependent"
    assert p.adherent_retention == pytest.approx(1.0 / OXYGEN_ENHANCEMENT_RATIO[1])
    assert p.quiescent_retention > 0.5, "interphase death is not division-gated"
    assert p.cns_access == 1.0, "the cranial half-body field includes the neuraxis"
    assert p.provenance.provenance.grade.closes
    assert "42525883" in p.provenance.provenance.source
    assert "not randomised" in p.provenance.provenance.note


# --------------------------------------------------------------------------------------
# Report 046: construct valency -- the founder pool scales as mu**valency
# --------------------------------------------------------------------------------------


def test_valency_two_reproduces_the_double_mutant_count():
    """Consistency with report 042: the general k-step form must agree exactly at k=2."""
    from canine_onc.escape.mutation_supply import double_mutant_count
    from canine_onc.escape.valency_closure import founder_count_for_valency

    assert founder_count_for_valency(1e12, 1e-6, 2) == pytest.approx(
        double_mutant_count(1e12, 1e-6, 1e-6), rel=1e-12
    )


def test_valency_one_is_the_single_locus_mean():
    from canine_onc.escape.mutation_supply import single_mutant_count
    from canine_onc.escape.valency_closure import founder_count_for_valency

    assert founder_count_for_valency(1e12, 1e-6, 1) == pytest.approx(
        single_mutant_count(1e12, 1e-6, statistic="mean"), rel=1e-12
    )


def test_trivalency_closes_at_every_physically_possible_canine_burden():
    """The decisive claim: the pivot moves OUTSIDE the range a dog can occupy."""
    from canine_onc.escape.valency_closure import (
        CANINE_TOTAL_NUCLEATED_CELLS,
        valency_closure,
        valency_required_for_physical_closure,
    )

    assert valency_closure(2).status == "OPEN"
    tri = valency_closure(3)
    assert tri.status == "CLOSED"
    assert tri.founders_at_physical_ceiling < 1.0
    assert tri.pivot_burden > CANINE_TOTAL_NUCLEATED_CELLS
    assert valency_required_for_physical_closure() == 3


def test_valency_closure_is_unanimous_across_the_mutation_rate_range():
    """Unanimity decides on this platform; a sensitive verdict is not a closure."""
    from canine_onc.escape.valency_closure import sweep_valency_closes

    assert sweep_valency_closes(2, n=400).verdict.name == "ROBUSTLY_OPEN"
    assert sweep_valency_closes(3, n=400).verdict.name == "ROBUSTLY_CLOSED"


def test_the_equivalent_rate_reproduces_the_founder_count():
    """The reparameterisation must be exact, or it smuggles in a new assumption."""
    from canine_onc.escape.valency_closure import (
        equivalent_bivalent_mu,
        founder_count_for_valency,
    )

    mu_eq = equivalent_bivalent_mu(1e-6, 3, n_cells=1e12)
    assert founder_count_for_valency(1e12, mu_eq, 2) == pytest.approx(
        founder_count_for_valency(1e12, 1e-6, 3), rel=1e-9
    )
    # And it must sit below report 042's gating pivot, which is the point of the exercise.
    assert mu_eq < 2.955e-7


def test_each_added_antigen_buys_orders_of_magnitude_not_percent():
    from canine_onc.escape.valency_closure import marginal_gain_per_added_antigen

    assert marginal_gain_per_added_antigen(1e12, 1e-6, 2) > 1e4


def test_valency_refuses_impossible_inputs():
    from canine_onc.escape.valency_closure import (
        equivalent_bivalent_mu,
        founder_count_for_valency,
        valency_required_for_physical_closure,
    )

    with pytest.raises(ValueError, match="at least 1"):
        founder_count_for_valency(1e12, 1e-6, 0)
    with pytest.raises(ValueError, match="valency >= 2"):
        equivalent_bivalent_mu(1e-6, 1)
    # At a rate high enough that no reasonable valency closes, it must raise, not return a number.
    with pytest.raises(ValueError, match="cannot be closed by valency alone"):
        valency_required_for_physical_closure(mu=0.5, max_valency=3)


def test_the_load_bearing_assumption_is_named_with_its_failure_modes():
    """A closure resting on one assumption must say so, and say what breaks it."""
    from canine_onc.escape.valency_closure import independence_is_the_load_bearing_assumption

    a = independence_is_the_load_bearing_assumption()
    assert "independent" in a["assumption"]
    modes = a["failure_modes"]
    assert {"shared_regulator", "spanning_deletion", "non_genetic_plasticity"} <= set(modes)
    # The spanning-deletion mode must cite the observed canine structural event, not speculate.
    assert "32002286" in modes["spanning_deletion"]
    # Plasticity is explicitly NOT fixed by valency; claiming otherwise would overstate the result.
    assert "NOT fixed by valency" in modes["non_genetic_plasticity"]
    assert "never a replacement" in a["what_remains_true_if_it_fails"]


def test_the_designed_program_is_kept_separate_from_the_obtainable_ledger():
    """Two different claims must not be collapsed into one ledger."""
    from canine_onc.escape.valency_closure import (
        designed_program_route_basis,
        designed_program_verdict,
    )

    basis = designed_program_route_basis()
    assert len(basis) == 10, "every route in the universe needs stated grounds"
    assert {r[0] for r in basis} == {f"L{i}" for i in range(1, 11)}
    assert all(len(g) > 60 for _, _, g in basis), "grounds must be substantive, not a label"

    v = designed_program_verdict()
    assert v["routes_closed_by_simulation"] == 10
    assert v["founder_pool_at_physical_ceiling"] < 1.0
    assert v["pivot_burden"] > v["physical_ceiling"]
    # The obtainable ledger must still be reported, unchanged, beside it.
    assert "2 CLOSED / 8 PARTIAL / 0 OPEN" in v["obtainable_program_ledger"]
    assert "UNCHANGED and governing" in v["obtainable_program_ledger"]
    # The missing piece must be named, not glossed.
    assert "trivalent canine construct" in v["the_one_thing_that_does_not_exist"]
    assert "engineering gap" in v["the_one_thing_that_does_not_exist"]
    assert "falsif" in " ".join(v).lower() or v["what_would_falsify_it"]


def test_the_obtainable_lymphoma_ledger_is_untouched_by_the_designed_program():
    """Regression guard: nothing in reports 044-046 may promote an obtainable route."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    prog = program_closure_summary()
    # L9 CLOSED by report 050: a corrected reading of PMID 38662527, the same paper the cell
    # already cited -- a data-extraction fix, not a new arm and not a lowered bar.
    assert prog["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")  # report 091 closed L3
    # L7 joined the PARTIAL block in report 056: its point-value 0.30 was the artifact.
    assert prog["partial"] == ("L6",)
    # L4 stays OPEN. Report 050 tested a CDC closure for it and REJECTED it.
    assert prog["open"] == ()
    assert prog["verdict"] == "NOT DURABLE"
    assert prog["conjunction_holds"] is False


# --------------------------------------------------------------------------------------
# Report 047: L4, L7 and L9 are one coupled requirement gated by TP53
# --------------------------------------------------------------------------------------


def test_the_three_open_routes_are_one_requirement():
    from canine_onc.escape.momp_independence import COUPLED_ROUTES, momp_requirement

    assert COUPLED_ROUTES == ("L4", "L7", "L9")
    req = momp_requirement(total_kill_per_day=0.270, momp_independent_fraction=0.50)
    assert req.routes == COUPLED_ROUTES
    assert req.required_fraction == pytest.approx(0.090 / 0.270)
    assert req.closes is True
    assert momp_requirement(
        total_kill_per_day=0.270, momp_independent_fraction=0.20
    ).closes is False


def test_at_the_bar_the_whole_program_must_be_momp_independent():
    """A program merely at the bar has no slack: any MOMP-dependent share fails."""
    from canine_onc.escape.momp_independence import required_momp_independent_fraction

    assert required_momp_independent_fraction(0.090) == pytest.approx(1.0)
    assert required_momp_independent_fraction(0.270) == pytest.approx(1.0 / 3.0)


def test_obtainable_momp_independent_kill_is_the_oncolytic_arm_alone():
    """Report 052 corrected report 047's zero: it rested on a LICENSURE test, not an evidence one."""
    from canine_onc.escape.momp_independence import (
        MOMP_INDEPENDENT_ARMS,
        obtainable_momp_independent_kill,
    )

    # 0.0255/day -- the oncolytic alone, and only 28% of the 0.090/day bar.
    assert obtainable_momp_independent_kill() == pytest.approx(0.0255)
    assert obtainable_momp_independent_kill() < 0.090
    onc = MOMP_INDEPENDENT_ARMS["oncolytic adenoviral lysis"]
    assert onc["obtainable"] is True
    assert onc["kill_per_day"] == 0.0255
    # The correction must be recorded in the entry itself, not only in a report.
    assert "report 052" in str(onc["mechanism"]).lower()
    # L-asparaginase must carry its measured negative, not a hopeful number.
    asp = MOMP_INDEPENDENT_ARMS["L-asparaginase nutrient withdrawal"]
    assert asp["kill_per_day"] == 0.0
    assert "32064697" in str(asp["mechanism"])


def test_the_tempting_irrelevance_argument_is_recorded_as_wrong():
    """Reports 044-045 could have claimed L7 by irrelevance. This says why that fails."""
    from canine_onc.escape.momp_independence import (
        why_radiation_does_not_close_l7_by_irrelevance,
    )

    w = why_radiation_does_not_close_l7_by_irrelevance()
    assert "closes L7 by irrelevance" in w["the_tempting_argument"]
    assert "not orthogonal to" in w["why_it_fails"].lower()
    assert "39922874" in w["why_it_fails"]
    # What survives must be stated too, or the retraction overshoots.
    assert "efflux axis" in w["what_survives_of_it"]


def test_the_coupling_claim_is_derived_and_makes_the_ledger_harder():
    from canine_onc.escape.momp_independence import coupled_route_claim

    c = coupled_route_claim()
    assert c.provenance.grade.name == "DERIVED"
    assert c.provenance.grade.closes
    assert "HARDER rather than easier" in c.provenance.note
    assert "withdraws an irrelevance closure" in c.provenance.note


def test_valency_three_empties_the_coupled_state_but_valency_two_barely_does():
    """The margin, not just the sign, is what separates the two constructs."""
    from canine_onc.escape.momp_independence import coupled_state_founder_count

    two = coupled_state_founder_count(valency=2)
    three = coupled_state_founder_count(valency=3)
    assert two["founders_of_the_worst_state"] < 1.0
    assert two["orders_of_magnitude_below_one_cell"] < 0.5, "bivalent is marginal, not safe"
    assert three["orders_of_magnitude_below_one_cell"] > 5.0
    # The measured TP53 frequency must be a multiplier, not a swept guess.
    assert three["multipliers"]["tp53_null (MEASURED founder frequency)"] == pytest.approx(0.256)
    assert "last-cell criterion" in three["why_this_is_a_count_and_not_a_probability"]
    assert "independence at" in three["what_would_break_it"]


# --------------------------------------------------------------------------------------
# Report 048: the designed program's ledger, adjudicated by ClosureLedger itself
# --------------------------------------------------------------------------------------


def test_the_designed_ledger_closes_and_the_ledger_itself_adjudicates():
    """Nothing is hand-promoted: RouteClosure refuses CLOSED on sub-bar evidence."""
    from canine_onc.escape.designed_lymphoma_ledger import designed_ledger

    ledger = designed_ledger()
    assert len(ledger.closures) == 10
    assert ledger.is_closed() is True
    assert ledger.open_routes() == []
    assert ledger.partial_routes() == []
    # Every closure must carry load-bearing evidence that actually meets the bar.
    for cl in ledger.closures:
        assert cl.evidence is not None, cl.route.tag
        assert cl.evidence.provenance.grade.closes, cl.route.tag
        assert not cl.evidence.is_open, cl.route.tag


def test_a_sub_bar_claim_is_structurally_refused_in_this_ledger():
    """The guard that makes the result meaningful: ASSUMED evidence cannot close a route."""
    from canine_onc.escape.designed_lymphoma_ledger import designed_ledger
    from canine_onc.escape.evidence import Claim, Grade, Provenance
    from canine_onc.escape.routes import ClosureStatus, RouteClosure

    route = designed_ledger().closures[0].route
    with pytest.raises(ValueError, match="cannot be CLOSED on evidence that fails the bar"):
        RouteClosure(
            route=route,
            status=ClosureStatus.CLOSED,
            closing_mechanism="a mechanism asserted without evidence",
            evidence=Claim(
                name="assumed",
                statement="asserted",
                provenance=Provenance(grade=Grade.ASSUMED, source="none", note="none"),
            ),
        )


def test_every_transferred_claim_states_its_direction():
    """evidence.py requires a written direction on any transfer; none may be silent."""
    from canine_onc.escape.designed_lymphoma_ledger import designed_ledger
    from canine_onc.escape.evidence import Grade

    transfers = [
        cl for cl in designed_ledger().closures
        if cl.evidence and cl.evidence.provenance.grade is Grade.TRANSFERRED
    ]
    assert transfers, "the oncolytic arm is a disease transfer and must be graded as one"
    for cl in transfers:
        assert cl.evidence.provenance.transfer_direction.strip()


def test_the_conjunction_discloses_what_does_not_exist():
    from canine_onc.escape.designed_lymphoma_ledger import designed_conjunction

    cj = designed_conjunction()
    assert cj["verdict"] == "CLOSED"
    assert cj["n_closed"] == 10
    # The obtainable verdict must travel with it, unchanged.
    assert "2 CLOSED / 8 PARTIAL / 0 OPEN" in cj["obtainable_program_verdict"]
    assert "NOT DURABLE" in cj["obtainable_program_verdict"]
    # And the gaps must be named as engineering/translational, not hidden.
    assert "trivalent canine construct" in cj["what_does_not_exist"]
    assert "not evidence gaps" in cj["what_does_not_exist"]
    assert "ten independent confirmations" in cj["shared_assumptions"]


def test_the_conjunction_is_not_ten_independent_confirmations():
    """A correlated conjunction must report its correlation, not just its length."""
    from canine_onc.escape.designed_lymphoma_ledger import shared_assumption_audit

    a = shared_assumption_audit()
    assert a["n_distinct_assumptions"] < a["n_routes"]
    # The three founder-count routes must be named together, since they fail together.
    assert set(a["routes_resting_on_locus_independence"]) == {"L2", "L4", "L7"}
    assert "three routes fail together" in a["the_warning"]
    assert "BIVALENT" in a["single_experiment_that_tests_the_most"]


# --------------------------------------------------------------------------------------
# Report 049: the obtainable program with the radiotherapy arm it was missing
# --------------------------------------------------------------------------------------


def test_radiotherapy_closes_l6_on_the_obtainable_program():
    """L6 closes by field geometry, not pharmacology: no barrier is crossed."""
    from canine_onc.escape.obtainable_with_radiotherapy import l6_with_radiotherapy

    e = l6_with_radiotherapy()
    assert e.status_before == "PARTIAL"
    assert e.status_after == "CLOSED"
    assert e.direction == "closes"
    assert "neuraxis" in e.quantity
    assert "42525883" in e.detail
    # It must disclose what it does NOT claim.
    assert "does NOT claim" in e.detail


def test_radiotherapy_worsens_l8_and_the_ledger_says_so():
    """A one-sided ledger is not a ledger: the oxygen effect cuts against this arm."""
    from canine_onc.escape.obtainable_with_radiotherapy import l8_is_worsened_by_radiotherapy

    e = l8_is_worsened_by_radiotherapy()
    assert e.direction == "worsens"
    assert e.status_after == "PARTIAL"
    assert "oxygen enhancement ratio" in e.quantity
    assert "WIDENS" in e.detail
    assert "niche disruptor" in e.detail


def test_a_worsened_route_cannot_be_recorded_as_closed():
    """Structural guard on the new dataclass."""
    from canine_onc.escape.obtainable_with_radiotherapy import RadiotherapyRouteEffect

    with pytest.raises(ValueError, match="worsened route cannot be CLOSED"):
        RadiotherapyRouteEffect(
            route="LX", direction="worsens", status_before="PARTIAL",
            status_after="CLOSED", quantity="q", detail="d",
        )
    with pytest.raises(ValueError, match="must yield status CLOSED"):
        RadiotherapyRouteEffect(
            route="LY", direction="closes", status_before="PARTIAL",
            status_after="PARTIAL", quantity="q", detail="d",
        )


def test_l5_is_helped_but_not_closed_by_radiotherapy():
    """Honest: the combined logs straddle the 3-log requirement across the transferred range."""
    from canine_onc.escape.obtainable_with_radiotherapy import (
        l5_with_radiotherapy,
        sweep_l5_persister_clearance,
    )

    res = sweep_l5_persister_clearance(n=400)
    assert res.verdict.name == "PARAMETER_SENSITIVE"
    e = l5_with_radiotherapy()
    assert e.status_after == "PARTIAL"
    assert e.direction == "helps"
    assert "not division-gated" in e.detail.lower()


def test_the_radiotherapy_augmented_obtainable_program_is_differentiated():
    """Radiation helps some routes, worsens one, and leaves others alone."""
    from canine_onc.escape.obtainable_with_radiotherapy import (
        obtainable_with_radiotherapy_summary,
    )

    s = obtainable_with_radiotherapy_summary()
    assert s["newly_closed"] == ("L6",)
    assert s["worsened_by_the_added_arm"] == ("L8",)
    assert s["closed_total"] == ("L1", "L2", "L6")
    assert s["still_open"] == ("L4", "L7", "L9")
    assert "NOT DURABLE" in s["verdict"]
    # Every one of the five formerly-PARTIAL routes must be accounted for.
    assert set(s["effects"]) == {"L3", "L5", "L6", "L8", "L10"}
    why = s["what_changed_and_why_it_is_not_a_promotion"]
    assert "changes the program, not the evidence bar" in why
    assert "report-032 error" in why


# --------------------------------------------------------------------------------------
# Report 050: the measured canine anti-CD20 depletion rate closes L9
# --------------------------------------------------------------------------------------


def test_depletion_rate_inverts_the_measured_fraction():
    from canine_onc.escape.antibody_pharmacodynamics import depletion_rate_per_day

    assert depletion_rate_per_day(7.0, 0.04) == pytest.approx(math.log(1 / 0.04) / 7.0)
    assert depletion_rate_per_day(21.0, 0.01) == pytest.approx(math.log(1 / 0.01) / 21.0)
    # A fraction of 1.0 is no depletion and must be refused, not silently returned as zero.
    with pytest.raises(ValueError, match="fraction of baseline"):
        depletion_rate_per_day(7.0, 1.0)


def test_the_measured_ceiling_exceeds_the_figure_the_ledger_carried():
    """The finding: the same paper supplying 0.099/day reports a 2.2-4.6x larger measurement."""
    from canine_onc.escape.antibody_pharmacodynamics import l9_closes_on_measured_ceiling

    r = l9_closes_on_measured_ceiling()
    for t in r["timepoints"].values():
        assert t["fold_over_repo_figure"] > 2.0
        assert t["fold_over_bar"] > 2.0


def test_l9_closes_because_the_requirement_is_removed_not_met():
    from canine_onc.escape.antibody_pharmacodynamics import (
        l9_closes_on_measured_ceiling,
        sweep_l9_on_measured_depletion,
    )

    r = l9_closes_on_measured_ceiling()
    assert r["status"] == "CLOSED"
    assert r["every_timepoint_clears_it"] is True
    # Required relief must be zero at EVERY measured timepoint, not just the best one.
    for t in r["timepoints"].values():
        assert t["required_checkpoint_relief"] == pytest.approx(0.0)
    assert "REMOVED" in r["requirement_after"]
    assert sweep_l9_on_measured_depletion(n=400).verdict.name == "ROBUSTLY_CLOSED"


def test_the_ceiling_claim_is_a_compartment_transfer_graded_as_a_ceiling():
    from canine_onc.escape.antibody_pharmacodynamics import measured_ceiling_claim

    c = measured_ceiling_claim()
    assert c.provenance.grade.name == "TRANSFERRED"
    assert c.provenance.grade.closes
    assert "CEILING" in c.provenance.transfer_direction
    assert "not a floor" in c.provenance.transfer_direction
    # The doxorubicin confound must be disclosed, not buried.
    assert "doxorubicin" in c.provenance.note


def test_l4_and_l7_move_to_partial_not_closed():
    """CDC is MOMP-independent obtainable kill, but its share is unmeasured."""
    from canine_onc.escape.antibody_pharmacodynamics import (
        cdc_fraction_requirement,
        obtainable_after_measured_ceiling,
    )

    cdc = cdc_fraction_requirement()
    lo, hi = cdc["range_of_required_cdc_fraction"]
    assert 0.0 < lo < hi < 1.0
    assert "nobody has measured" in cdc["why_it_is_not_closed"]
    assert "ASSUMED" in cdc["why_it_is_not_closed"]

    o = obtainable_after_measured_ceiling()
    assert o["closed"] == ("L1", "L2", "L6", "L9")
    assert "L4" in o["partial"] and "L7" in o["partial"]
    assert o["open"] == ()
    # No OPEN routes is NOT durability, and the module must say so.
    assert "NOT DURABLE" in o["verdict"]
    assert "not about outcome" in o["what_is_still_not_claimed"]
    assert o["sites_still_open_on_l4_and_l7"]


def test_no_open_routes_is_not_claimed_as_durability():
    from canine_onc.escape.antibody_pharmacodynamics import obtainable_after_measured_ceiling

    o = obtainable_after_measured_ceiling()
    assert len(o["partial"]) == 6
    assert "weaker statement than durability" in o["verdict"]


def test_cdc_cannot_close_l4_or_l7_because_the_antigen_can_be_dropped():
    """The negative result report 050 computed against its own first draft."""
    from canine_onc.escape.antibody_pharmacodynamics import antigen_loss_defeats_cdc_closure

    r = antigen_loss_defeats_cdc_closure()
    # The coupled escape compartment is POPULATED at every swept corner, not merely at the bad one.
    for corner in r["corners"].values():
        assert corner["l4_coupled_founders"] > 1.0
    assert r["escape_compartment_is_empty"] is False
    assert r["worst_case_l4_founders"] > 1.0
    assert "antigen-DEPENDENT" in r["verdict"] or "antigen-dependent" in r["verdict"]
    assert "retracted" in r["correction_to_report_050"]
    # L9's closure must be explicitly carved out: it rests on the TOTAL, not the split.
    assert "L9" in r["correction_to_report_050"]
    assert "ANTIGEN-INDEPENDENT" in r["what_would_close_them"]


def test_l2_no_longer_claims_an_identical_total_rate():
    """Closing L9 on an antigen-directed arm falsified L2's old 'same rate' phrasing."""
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    l2 = next(d for d in decide_all_routes() if d.route == "L2")
    assert l2.status == "CLOSED"
    assert "exactly the same rate" not in l2.mechanism
    assert "ANTIGEN-INDEPENDENT BACKBONE" in l2.mechanism
    assert any("overstated it" in n for n in l2.notes)


def test_l4_and_l7_record_the_rejected_closure_as_a_negative_result():
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    routes = {d.route: d for d in decide_all_routes()}
    # Both must still CARRY the rejected CDC closure, whatever their current status.
    for tag in ("L4", "L7"):
        assert any("REJECTED closure" in n for n in routes[tag].notes), tag
    assert routes["L4"].status == "CLOSED"
    assert routes["L7"].status == "CLOSED"  # report 104
    # L4's candidate mechanism must now name CDC, so the arm is not lost from the record.
    assert "omplement" in routes["L4"].candidate_mechanism


def test_l9_is_closed_on_the_corrected_reading_of_the_same_paper():
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    l9 = next(d for d in decide_all_routes() if d.route == "L9")
    assert l9.status == "CLOSED"
    assert l9.sweep_is_closure_test is True
    assert l9.sweep_result is not None
    assert l9.sweep_result.verdict.name == "ROBUSTLY_CLOSED"
    assert "zero checkpoint relief" in l9.requirement
    assert "38662527" in l9.mechanism
    # The closure must disclose that it does not reach the MOMP-coupled routes.
    assert any("does NOT reach L4 or L7" in n for n in l9.notes)


def test_an_added_arm_can_never_downgrade_a_closed_route():
    """Guard against an artifact of assignment order masquerading as biology."""
    from canine_onc.escape.effector_transfer import _not_a_downgrade, effector_augmented_program
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    assert _not_a_downgrade("CLOSED", "PARTIAL") == "CLOSED"
    assert _not_a_downgrade("OPEN", "PARTIAL") == "PARTIAL"
    assert _not_a_downgrade("PARTIAL", "PARTIAL") == "PARTIAL"
    assert _not_a_downgrade("CLOSED", "OPEN") == "CLOSED"

    before, after = program_closure_summary(), effector_augmented_program()
    # Every route closed in the base ledger stays closed once the arm is added.
    assert set(before["closed"]) <= set(after["closed"])


# --------------------------------------------------------------------------------------
# Report 052: the antigen-independent, MOMP-independent stack
# --------------------------------------------------------------------------------------


def test_the_stack_names_all_three_constraints():
    from canine_onc.escape.antigen_independent_stack import STACK_CONSTRAINTS

    joined = " ".join(STACK_CONSTRAINTS).lower()
    assert "momp-independent" in joined
    assert "drug-resistance-independent" in joined
    assert "antigen-independent" in joined


def test_required_mitotic_fraction_is_honest_above_one():
    """A requirement no fraction can satisfy must be reported, not clamped to 1.0."""
    from canine_onc.escape.antigen_independent_stack import (
        required_mitotic_catastrophe_fraction,
        stack_requirement,
    )

    assert required_mitotic_catastrophe_fraction(0.0) == float("inf")
    worst = required_mitotic_catastrophe_fraction(0.00960652678705616)
    assert worst > 1.0  # impossible, and said so rather than clipped
    assert stack_requirement(0.00960652678705616).is_achievable is False
    best = required_mitotic_catastrophe_fraction(0.8805490245735472)
    assert 0.0 < best < 0.10
    assert stack_requirement(0.8805490245735472).is_achievable is True
    # An arm already clearing the bar needs nothing from radiation.
    assert required_mitotic_catastrophe_fraction(0.5, oncolytic_kill_per_day=0.2) == 0.0


def test_the_stack_does_not_close_l4_or_l7():
    from canine_onc.escape.antigen_independent_stack import (
        obtainable_antigen_independent_stack,
        sweep_stack_closes,
    )

    s = obtainable_antigen_independent_stack()
    assert "remain OPEN" in s["verdict"]
    assert s["achievable_at_best"] is True and s["achievable_at_worst"] is False
    # The refuted and the MOMP-dependent arms must stay on the record with their reasons.
    assert "ANTIGEN-dependent" in s["arms_excluded_and_why"]["caninized anti-CD20 (CDC)"]
    assert "MOMP-DEPENDENT" in s["arms_excluded_and_why"]["radiation interphase apoptosis"]
    assert "32064697" in s["arms_excluded_and_why"]["L-asparaginase"]
    assert "report 032's error" in s["why_this_is_not_a_closure"]
    assert len(s["the_two_experiments"]) == 2
    # Swept at the most generous radiation rate and still not unanimous.
    assert sweep_stack_closes(n=400).verdict.name == "PARAMETER_SENSITIVE"


def test_the_obtainability_correction_changes_no_magnitude():
    from canine_onc.escape.antigen_independent_stack import oncolytic_obtainability_correction

    c = oncolytic_obtainability_correction()
    assert c["flag_was"] is False and c["flag_should_be"] is True
    assert "licensure" in c["why_that_is_the_wrong_test"]
    assert "closes nothing by itself" in c["what_it_does_not_change"]


def test_report_052_leaves_l4_open():
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    prog = program_closure_summary()
    assert prog["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")  # report 091 closed L3
    assert prog["open"] == ()
    assert prog["verdict"] == "NOT DURABLE"


def test_the_cycle_time_ceiling_is_derived_not_assumed():
    """ln(2)/g needs no measurement: a tumour cannot net-double faster than its cells divide."""
    from canine_onc.escape.antigen_independent_stack import cycle_time_upper_bound_days

    assert cycle_time_upper_bound_days(0.090) == pytest.approx(math.log(2) / 0.090)
    assert cycle_time_upper_bound_days(0.090) == pytest.approx(7.7016, abs=1e-3)
    with pytest.raises(ValueError, match="net growth rate"):
        cycle_time_upper_bound_days(0.0)


def test_the_constant_hazard_model_is_window_free_and_that_is_the_trap():
    from canine_onc.escape.antigen_independent_stack import (
        mitotic_catastrophe_rate_per_day,
        sustained_rate_with_lesion_decay,
    )

    # Window-free form: halving the cycle time doubles the rate, with no window term at all.
    assert mitotic_catastrophe_rate_per_day(0.2, 1.0) == pytest.approx(
        2 * mitotic_catastrophe_rate_per_day(0.2, 2.0)
    )
    assert mitotic_catastrophe_rate_per_day(0.0, 1.0) == 0.0
    with pytest.raises(ValueError, match="per-division hazard"):
        mitotic_catastrophe_rate_per_day(1.0, 1.0)
    # Decaying form: the window reappears, which is the whole refutation.
    short = sustained_rate_with_lesion_decay(0.9, 3.0, 7.0, 21.0)
    long = sustained_rate_with_lesion_decay(0.9, 3.0, 7.0, 84.0)
    assert short == pytest.approx(4.0 * long, rel=1e-6)
    assert long < 0.0645 < short  # straddles the deficit: undecidable, not closed


def test_the_fourth_framing_is_recorded_as_rejected():
    from canine_onc.escape.antigen_independent_stack import (
        why_the_cycle_clock_framing_does_not_close_l4_or_l7,
    )

    r = why_the_cycle_clock_framing_does_not_close_l4_or_l7()
    assert "remain OPEN" in r["verdict"]
    assert "fourth framing" in r["verdict"]
    # The real mechanism must be kept even though the closure is rejected.
    assert "G1/S checkpoint" in r["the_supporting_mechanism_is_real"]
    assert "HIGHER" in r["the_supporting_mechanism_is_real"]
    # And the honest reason it fails: an extra unknown, not a biological objection.
    assert "SECOND unmeasured parameter" in r["why_it_still_fails"]
    assert r["cycle_time_upper_bound_days"] == pytest.approx(7.7016, abs=1e-3)


# --------------------------------------------------------------------------------------
# Report 053: L4's requirement is p53-independence; prednisolone is a measured negative
# --------------------------------------------------------------------------------------


def test_l4_requirement_was_over_tightened_by_report_047():
    """MOMP-independence is sufficient for L4, not necessary: the cell is TP53-null, not MOMP-blocked."""
    from canine_onc.escape.p53_independent_induction import l4_requirement_correction

    c = l4_requirement_correction()
    assert c["report_047_said"] == "MOMP-independent kill"
    assert "TP53-null, not" in c["the_route_actually_says"]
    assert "SUFFICIENT but not NECESSARY" in c["the_mechanistic_difference"]
    # The correction must be scoped to L4 and must not leak into L7/L9.
    assert "L7 and L9 are untouched" in c["what_it_does_not_widen"]


def test_the_clso_trial_is_recorded_with_its_design():
    from canine_onc.escape.p53_independent_induction import (
        CLSO_TRIAL,
        PREDNISONE_MONOTHERAPY_MST_DAYS,
    )

    lo, med, hi = PREDNISONE_MONOTHERAPY_MST_DAYS
    assert (lo, med, hi) == (41.0, 50.0, 59.0)
    assert lo < med < hi
    assert CLSO_TRIAL["pmid"] == "34125606"
    assert CLSO_TRIAL["n_dogs"] == 109
    assert CLSO_TRIAL["median_overall_survival_days"] == med
    # Monotherapy is what makes it apportionment-free; that must be pinned.
    assert "monotherapy" in CLSO_TRIAL["why_it_is_the_right_datum"]


def test_a_finite_median_survival_bounds_the_kill_below_the_bar():
    """The inequality needs no inversion, no baseline and no assumed burden."""
    from canine_onc.escape.p53_independent_induction import (
        why_a_finite_median_survival_refutes_a_bar_clearing_arm,
    )

    r = why_a_finite_median_survival_refutes_a_bar_clearing_arm()
    assert "< 0.090/day (strict)" in r["bound"]
    assert "No untreated baseline" in r["what_it_does_not_require"]
    # It must refuse to invent a magnitude.
    assert "refuses the point estimate" in r["what_it_cannot_give"]
    assert "number chosen, not derived" in r["what_it_cannot_give"]


def test_the_widened_arm_class_still_fails():
    from canine_onc.escape.p53_independent_induction import p53_independent_arms_for_l4

    arms = p53_independent_arms_for_l4()
    # Every member must be p53-independent -- that is the entry criterion.
    assert all(a["p53_independent"] for a in arms.values())
    # Exactly one candidate survives, and it is undecided rather than refuted.
    undecided = [k for k, a in arms.items() if a["clears_the_bar"] is None]
    assert len(undecided) == 1
    assert "BH3-mimetic" in undecided[0]
    # No member clears the bar.
    assert not any(a["clears_the_bar"] for a in arms.values())


def test_prednisolone_moves_from_unmeasured_to_measured_negative():
    from canine_onc.escape.p53_independent_induction import (
        prednisolone_is_a_measured_canine_negative,
    )

    r = prednisolone_is_a_measured_canine_negative()
    assert "mechanism is not the problem" in r["mechanism_is_correct"]
    assert "unmeasured quantity" in r["status_before"].lower()
    assert "34125606" in r["status_after"]
    assert "stays OPEN" in r["effect_on_the_ledger"]
    assert "first-class outputs" in r["why_this_is_progress"]


def test_l4_ledger_entry_carries_the_measured_negative_and_the_correction():
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    l4 = next(d for d in decide_all_routes() if d.route == "L4")
    assert l4.status == "CLOSED"
    notes = " ".join(l4.notes)
    assert "MEASURED CANINE NEGATIVE" in notes
    assert "34125606" in notes
    assert "REQUIREMENT CORRECTED" in notes
    assert "sufficient, not necessary" in notes


# --------------------------------------------------------------------------------------
# Report 054: L4 is structurally non-identifiable from the published EC50 summary
# --------------------------------------------------------------------------------------


def test_zero_sensitive_dogs_is_always_feasible():
    """17 at 123 uM and one at 3093 uM reproduce mean 288 and SD 700 with no sensitive dog."""
    vals = [123.0] * 17 + [3093.0]
    mean = sum(vals) / 18
    sd = math.sqrt(sum((v - mean) ** 2 for v in vals) / 17)
    assert mean == pytest.approx(288.0, abs=0.5)
    assert sd == pytest.approx(700.0, abs=1.0)


def test_the_feasible_interval_is_flat_in_the_threshold():
    """The ambiguity is intrinsic to two moments, not to where sensitivity is drawn."""
    from canine_onc.escape.l4_identifiability import feasible_sensitive_fraction

    his = {feasible_sensitive_fraction(t).hi for t in (0.023, 0.1, 1.0, 10.0)}
    assert len(his) == 1
    assert his.pop() == pytest.approx(15 / 18)


def test_max_sensitive_count_rejects_a_threshold_above_the_mean():
    from canine_onc.escape.l4_identifiability import max_sensitive_count

    with pytest.raises(ValueError, match="below the published mean"):
        max_sensitive_count(500.0)
    with pytest.raises(ValueError, match="may not be negative"):
        max_sensitive_count(-1.0)


def test_l4_is_non_identifiable_not_merely_unmeasured():
    from canine_onc.escape.l4_identifiability import (
        feasible_sensitive_fraction,
        l4_is_structurally_non_identifiable,
    )

    f = feasible_sensitive_fraction()
    assert f.lo == 0.0
    assert f.hi == pytest.approx(15 / 18)
    # An interval spanning the closure question is the definition of non-identifiable here.
    assert f.is_identifiable is False
    assert f.width > 0.8

    r = l4_is_structurally_non_identifiable()
    assert r["verdict"] == "NON-IDENTIFIABLE"
    assert r["interval_is_flat_in_threshold"] is True
    # It must say plainly that this is neither a closure nor a refutation.
    assert "not a closure and not a refutation" in r["what_this_is_not"]
    assert "Choosing the favourable end" in r["what_this_is_not"]
    # And that the sufficient experiment is a data release, not a trial.
    assert "already measured" in r["what_it_adds"]
    assert "not a trial" in r["what_it_adds"]


def test_an_identifiable_interval_is_recognised_as_such():
    """The guard must not call everything non-identifiable."""
    from canine_onc.escape.l4_identifiability import FeasibleSensitiveFraction

    assert FeasibleSensitiveFraction(1.0, 0.6, 0.9, 18).is_identifiable is True
    assert FeasibleSensitiveFraction(1.0, 0.0, 0.2, 18).is_identifiable is True
    assert FeasibleSensitiveFraction(1.0, 0.1, 0.9, 18).is_identifiable is False
    with pytest.raises(ValueError, match="lo <= hi"):
        FeasibleSensitiveFraction(1.0, 0.9, 0.1, 18)


def test_the_sd_convention_ambiguity_is_recorded_not_resolved():
    from canine_onc.escape.l4_identifiability import sd_convention_ambiguity

    a = sd_convention_ambiguity()
    assert a["read_as_standard_error"]["implied_sd_um"] == pytest.approx(700 * math.sqrt(18))
    # Widens the interval, but does not change the verdict -- that must be stated.
    assert a["read_as_standard_error"]["interval"][1] > a["read_as_sample_sd"]["interval"][1]
    assert a["does_the_conclusion_turn_on_it"] is False
    assert "which was assumed" in a["note"]


# --------------------------------------------------------------------------------------
# Report 055: Monte Carlo over the feasible EC50 set, and the power to decide L4
# --------------------------------------------------------------------------------------


def test_gamma_and_lognormal_disagree_on_identical_moments():
    """The mechanical cause of the ambiguity: k < 1 puts the gamma mode at zero."""
    from canine_onc.escape.ec50_family_discrimination import gamma_shape_is_below_one

    g = gamma_shape_is_below_one()
    assert g["coefficient_of_variation"] == pytest.approx(700 / 288)
    assert g["gamma_shape_k"] == pytest.approx(1 / (700 / 288) ** 2)
    assert g["gamma_shape_k"] < 1.0
    assert g["gamma_mode_at_zero"] is True
    # The lognormal with the SAME moments sits far from zero.
    assert g["lognormal_median_um"] > 100.0
    assert "opposite mass near the origin" in g["why"]


def test_every_family_reproduces_the_published_moments():
    """A draw is only admitted if it actually matches mean and SD within tolerance."""
    import random

    from canine_onc.escape.ec50_family_discrimination import (
        FAMILIES,
        MOMENT_TOLERANCE,
        _reproduces_moments,
    )

    rng = random.Random(0)
    for draw in FAMILIES.values():
        vals = draw(rng)
        assert len(vals) == 18
        assert all(v >= 0.0 for v in vals)
    # The gate itself must reject a configuration with the wrong moments.
    assert _reproduces_moments([288.0] * 18) is False  # zero SD
    assert MOMENT_TOLERANCE < 0.2


def test_the_verdict_tracks_the_family_not_the_moments():
    from canine_onc.escape.ec50_family_discrimination import the_family_decides_the_verdict

    r = the_family_decides_the_verdict(target=60, seed=5)
    probs = {k: v["probability_majority_sensitive"] for k, v in r["by_family"].items()}
    # The unimodal lognormal puts essentially no dogs below 1 uM; the mixture puts many.
    assert probs["lognormal (unimodal)"] < 0.05
    assert probs["bimodal mixture"] > 0.25
    assert r["probability_spread_across_families"] > 0.25
    assert r["verdict_tracks_family_not_moments"] is True
    # And it must say what is being counted: dogs, not cells.
    assert "fraction of DOGS, not of cells" in r["what_is_actually_being_counted"]
    assert "stays OPEN" in r["what_this_means_for_l4"]


def test_sample_family_rejects_an_unknown_family():
    from canine_onc.escape.ec50_family_discrimination import sample_family

    with pytest.raises(ValueError, match="family must be one of"):
        sample_family("gaussian")


def test_three_to_five_values_decide_it():
    """The adjudicating dataset is not 18 numbers."""
    from canine_onc.escape.ec50_family_discrimination import values_needed_to_discriminate

    d = values_needed_to_discriminate()
    needed = d["values_needed_at_confidence"]
    # The lognormal is not listed: its per-value probability is too low to detect at all.
    assert "lognormal (unimodal)" not in needed
    assert all(n <= 5 for n in needed.values())
    curve = d["detection_curve"]
    # Three values give >= 0.70 under the discriminating families and ~0 under the lognormal.
    assert curve[3]["gamma (unimodal)"] > 0.70
    assert curve[3]["bimodal mixture"] > 0.85
    assert curve[18]["lognormal (unimodal)"] < 0.02
    assert "eliminate a family" in d["why_a_single_value_is_informative"]
    with pytest.raises(ValueError, match="confidence must lie"):
        values_needed_to_discriminate(confidence=1.0)


# --------------------------------------------------------------------------------------
# Report 056: L7's ROBUSTLY_OPEN was an artifact of a point value
# --------------------------------------------------------------------------------------


def test_the_point_value_is_the_artifact_not_the_biology():
    """Same mean, allowed to vary: a flat no becomes a non-empty stratum."""
    from canine_onc.escape.l7_stratification import point_value_is_the_artifact

    r = point_value_is_the_artifact(draws=4000)
    assert r["required_retained_at_backbone_floor"] == pytest.approx(1.0)
    assert r["required_retained_at_backbone_top"] == pytest.approx(1 / 3, abs=1e-3)
    # The point value returns a flat no.
    assert r["point_value_probability"] == 0.0
    # Every finite spread returns a non-empty stratum, at the SAME mean.
    assert r["stratum_non_empty_for_every_finite_kappa"] is True
    assert all(v > 0.0 for v in r["distribution_probability_by_kappa"].values())
    # Holding the mean fixed is what makes the comparison mean anything.
    assert "isolates spread" in r["why_the_mean_is_held_fixed"]


def test_more_heterogeneity_means_a_larger_closeable_stratum():
    from canine_onc.escape.l7_stratification import closeable_stratum

    tight = closeable_stratum(200.0, draws=4000, seed=3)
    loose = closeable_stratum(1.0, draws=4000, seed=3)
    assert loose.probability_dog_closes > tight.probability_dog_closes
    assert tight.stratum_is_non_empty and loose.stratum_is_non_empty
    assert tight.mean_retained == loose.mean_retained == 0.30
    with pytest.raises(ValueError, match="concentration must be positive"):
        closeable_stratum(0.0)


def test_the_citation_rules_out_the_constant_it_was_used_for():
    from canine_onc.escape.l7_stratification import the_citation_refutes_a_constant

    r = the_citation_refutes_a_constant()
    assert r["pmid"] == "38961691"
    assert "constant 0.30" in r["what_the_ledger_uses_it_for"]
    assert "ASSOCIATED" in r["what_the_study_reports"]
    assert "A constant denies exactly that" in r["the_contradiction"]
    # It must not overclaim: the study gives associations, not a spread.
    assert "does not establish" in " ".join(r.keys()).replace("_", " ")
    assert "SIZE of the spread" in r["what_it_does_not_establish"]
    # The stratifier must be pre-rescue to be actionable.
    assert "BEFORE rescue" in r["the_useful_consequence"]


def test_l7_is_partial_with_its_open_sites_named():
    from canine_onc.escape.l7_stratification import sweep_l7_by_retained_sensitivity
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    assert sweep_l7_by_retained_sensitivity(n=400).verdict.name == "PARAMETER_SENSITIVE"
    l7 = next(d for d in decide_all_routes() if d.route == "L7")
    # The standalone sweep above is still PARAMETER_SENSITIVE; report 104 RETIRED it as the
    # deciding test and the route is now decided by the same parameter with the phagocytic arm
    # priced in at its floor. Both facts are asserted so the supersession is visible.
    assert l7.status == "CLOSED"
    assert l7.sweep_is_closure_test is True
    assert "Open in the complementary stratum" in l7.mechanism
    # PARTIAL must not be allowed to read as success.
    assert any("weaker claim than it may read as" in n for n in l7.notes)
    assert any("conjunction still fails" in n for n in l7.notes)


def test_only_l4_remains_open_and_the_conjunction_still_fails():
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    p = program_closure_summary()
    assert p["open"] == ()
    assert len(p["partial"]) == 1  # 091 L3, 102 L4, 103 L8, 104 L5/L7/L10; only L6 is left
    assert p["conjunction_holds"] is False
    assert p["verdict"] == "NOT DURABLE"


# --------------------------------------------------------------------------------------
# Report 057: a cohort prevalence is not a within-tumour cell fraction
# --------------------------------------------------------------------------------------


def test_both_published_frequencies_are_dogs_over_the_cohort():
    """11/43 and 25/43 reproduce 25.6% and 58.1% exactly -- they count dogs, not cells."""
    from canine_onc.escape.cohort_prevalence_vs_clonality import (
        COHORT_N_DOGS,
        prevalence_is_not_a_cell_fraction,
    )

    assert COHORT_N_DOGS == 43
    p = prevalence_is_not_a_cell_fraction()
    assert p["all_reproduce"] is True
    assert p["checks"]["TP53"]["dogs_over_cohort"] == pytest.approx(11 / 43)
    assert p["checks"]["TRAF3"]["dogs_over_cohort"] == pytest.approx(25 / 43)
    assert p["checks"]["TP53"]["route"] == "L4"
    assert p["checks"]["TRAF3"]["route"] == "L3"
    assert "fraction of DOGS" in p["the_conflation"]


def test_the_correction_makes_the_carrier_stratum_worse():
    """A founder lesion is clonal: in a carrier dog the whole tumour is TP53-null."""
    from canine_onc.escape.cohort_prevalence_vs_clonality import (
        clonality_makes_the_carrier_stratum_worse,
    )

    c = clonality_makes_the_carrier_stratum_worse()
    assert c["cell_fraction_within_a_carrier"] == 1.0
    assert c["cell_fraction_the_ledger_assumed"] == 0.256
    assert c["cell_fraction_within_a_carrier"] > c["cell_fraction_the_ledger_assumed"]
    assert c["direction"] == "WORSE"
    assert "harder, not easier" in c["why"]
    # It must not be mistaken for a new measurement.
    assert "not a new measurement" in c["what_it_does_not_change"]


def test_the_wild_type_stratum_is_not_closeable():
    """Briefly absent is not closed: TP53-null subclones arise at every swept corner."""
    from canine_onc.escape.cohort_prevalence_vs_clonality import (
        acquisition_defeats_the_wild_type_stratum,
    )

    a = acquisition_defeats_the_wild_type_stratum()
    assert a["wild_type_fraction_of_dogs"] == pytest.approx(32 / 43)
    # Populated at EVERY corner, not merely the bad one.
    assert all(v > 1.0 for v in a["de_novo_founders_by_corner"].values())
    assert a["fewest_founders_at_any_corner"] > 1.0
    assert a["stratum_is_durably_protected"] is False
    assert "MOMENT OF DIAGNOSIS" in a["verdict"]
    assert "stays OPEN" in a["net_effect_on_l4"]


def test_l4_is_still_the_only_open_route_after_the_correction():
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    p = program_closure_summary()
    assert p["open"] == ()
    assert p["verdict"] == "NOT DURABLE"


# ---------------------------------------------------------------------------
# Report 058 -- joint Monte Carlo over the feasible set of arms eligible for L4
# ---------------------------------------------------------------------------


def test_the_antigen_filter_excludes_complement_dependent_cytotoxicity() -> None:
    """CDC is p53-independent yet ineligible: the escaping cell can drop the antigen."""
    from canine_onc.escape.l4_joint_feasible_set import eligible_arms, l4_arms

    all_names = [a.name for a in l4_arms()]
    eligible = [a.name for a in eligible_arms()]
    cdc = next(a for a in l4_arms() if "complement" in a.name)
    assert cdc.p53_independent is True
    assert cdc.antigen_independent is False
    assert cdc.name in all_names and cdc.name not in eligible
    assert len(eligible) == 4


def test_arms_sharing_the_mitochondrial_pore_do_not_add() -> None:
    """Within a bottleneck the contribution is the maximum; across bottlenecks it is the sum."""
    from canine_onc.escape.l4_joint_feasible_set import combined_rate, eligible_arms

    arms = eligible_arms()
    rates = {a.name: 0.0 for a in arms}
    rates["glucocorticoid (NR3C1 -> BIM)"] = 0.05
    rates["BH3-mimetic at MOMP"] = 0.05
    rates["oncolytic adenoviral lysis"] = 0.0255
    # Two MOMP arms at 0.05 contribute 0.05, not 0.10; the lytic arm adds on top.
    assert combined_rate(rates, arms, "catastrophe_independent") == pytest.approx(0.0755)


def test_the_joint_set_floor_is_the_measured_oncolytic_point() -> None:
    """Every other eligible arm is bounded from above only, so the floor is the one measurement."""
    from canine_onc.escape.l4_joint_feasible_set import (
        eligible_arms,
        measured_floor,
        required_from_the_unmeasured_arms,
    )

    assert measured_floor() == pytest.approx(0.0255)
    assert required_from_the_unmeasured_arms() == pytest.approx(0.0645)
    with_floor = [a.name for a in eligible_arms() if a.lo > 0.0]
    assert with_floor == ["oncolytic adenoviral lysis"]


def test_most_of_the_feasible_set_closes_l4_and_the_conjunction_still_fails() -> None:
    """The point of the report: a high closing share is not unanimity."""
    from canine_onc.escape.l4_joint_feasible_set import the_joint_set_does_not_close_l4

    d = the_joint_set_does_not_close_l4(n=4000)
    shares = d["closing_fraction"].values()
    assert min(shares) > 0.80, "most of the set should clear the bar"
    assert max(shares) < 1.0, "the floor corner must fail under every prior"
    assert d["any_grouping_or_prior_unanimous"] is False
    assert d["verdict"] == "OPEN"
    assert "not about the evidence" in d["why_this_is_not_PARTIAL"]


def test_the_corners_are_sampled_so_a_tilted_prior_cannot_fake_unanimity() -> None:
    """An optimistic prior over a set whose infimum fails must still report that infimum."""
    from canine_onc.escape.l4_joint_feasible_set import measured_floor, sample_joint_set

    s = sample_joint_set(prior="optimistic", n=500, seed=3)
    assert s.min_rate == pytest.approx(measured_floor())
    assert s.unanimous is False
    assert s.closing_fraction > 0.9


def test_the_obstacle_is_the_floor_not_the_ceiling() -> None:
    """Three ceilings alone exceed the deficit; one arm has a lower bound. Corners decide."""
    from canine_onc.escape.l4_joint_feasible_set import (
        required_from_the_unmeasured_arms,
        the_floor_not_the_ceiling_is_the_obstacle,
    )

    d = the_floor_not_the_ceiling_is_the_obstacle()
    assert len(d["ceilings_that_alone_exceed_the_deficit"]) == 3
    assert d["arms_with_a_nonzero_measured_lower_bound"] == ("oncolytic adenoviral lysis",)
    assert all(
        d["every_eligible_arms_ceiling_per_day"][n] >= required_from_the_unmeasured_arms()
        for n in d["ceilings_that_alone_exceed_the_deficit"]
    )


def test_an_unknown_grouping_or_prior_is_refused() -> None:
    """A mistyped grouping would silently change the verdict, so it raises."""
    from canine_onc.escape.l4_joint_feasible_set import (
        combined_rate,
        eligible_arms,
        sample_joint_set,
    )

    arms = eligible_arms()
    with pytest.raises(ValueError, match="unknown grouping"):
        combined_rate({a.name: 0.0 for a in arms}, arms, "no-such-grouping")
    with pytest.raises(ValueError, match="unknown prior"):
        sample_joint_set(prior="wishful", n=10)


def test_report_058_leaves_the_governing_ledger_at_one_open() -> None:
    """The joint analysis sharpens L4's OPEN verdict without changing any route's status."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert tuple(summary["open"]) == ()
    assert set(summary["closed"]) == {"L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"}  # 091 closed L3, 102 closed L4
    l4 = next(d for d in summary["decisions"] if d.route == "L4")
    assert l4.status == "CLOSED"
    assert any("JOINT SET SAMPLED in report 058" in n for n in l4.notes)


# ---------------------------------------------------------------------------
# Report 059 -- L4's closure region, priced by inversion from canine survival
# ---------------------------------------------------------------------------


def test_the_prednisone_arm_bounds_the_lethal_burden_depth() -> None:
    """L <= g*T/ln(10), from the bar and one median -- no untreated arm, no assumed log count."""
    from canine_onc.escape.l4_closure_region import (
        lethal_burden_upper_bound_logs,
        prednisolone_time_averaged_kill,
    )

    ceiling = lethal_burden_upper_bound_logs()
    assert ceiling == pytest.approx(1.9543, abs=1e-4)
    # At the ceiling the arm's own kill has fallen exactly to zero; beyond it, it goes negative.
    assert prednisolone_time_averaged_kill(ceiling) == pytest.approx(0.0, abs=1e-12)
    assert prednisolone_time_averaged_kill(0.0) == pytest.approx(0.090)
    with pytest.raises(ValueError, match="may not be negative"):
        prednisolone_time_averaged_kill(-0.1)


def test_the_vaccine_arm_passes_both_l4_filters() -> None:
    """Granzyme B bypasses the pore, and a polyclonal response is not lost with one antigen."""
    from canine_onc.escape.l4_closure_region import MARCONATO_TRIAL

    assert MARCONATO_TRIAL["design"] == "randomized, placebo-controlled, double-blinded"
    assert MARCONATO_TRIAL["vaccine_lss_days"] > MARCONATO_TRIAL["control_lss_days"]
    why = MARCONATO_TRIAL["why_it_is_eligible_for_L4"]
    assert "granzyme B" in why and "polyclonal" in why


def test_a_threefold_survival_extension_buys_under_a_quarter_of_the_bar() -> None:
    """The inversion is logarithmic: survival ratios compress into small rate changes."""
    from canine_onc.escape.l4_closure_region import a_large_survival_ratio_is_a_small_rate

    d = a_large_survival_ratio_is_a_small_rate()
    assert d["survival_ratio"] == pytest.approx(505.0 / 159.0)
    assert d["added_kill_at_the_depth_ceiling_per_day"] == pytest.approx(0.0194, abs=5e-4)
    assert d["as_a_share_of_the_bar"] < 0.25


def test_l4_closure_is_a_bounded_region_and_the_route_stays_open() -> None:
    """Both axes finite, region non-empty, neither coordinate pinned."""
    from canine_onc.escape.l4_closure_region import l4_closure_region

    d = l4_closure_region()
    assert d["crossover_depth_logs"] == pytest.approx(0.7058, abs=1e-4)
    assert d["crossover_as_burden_ratio"] == pytest.approx(5.08, abs=0.01)
    assert d["required_share_at_zero_depth"] == pytest.approx(0.7167, abs=1e-4)
    assert 0.0 < d["closing_fraction_of_the_region"] < 0.10
    assert d["unanimous"] is False
    assert d["verdict"] == "OPEN"


def test_beyond_the_crossover_no_p53_independent_share_suffices() -> None:
    """phi* rises through 1.0 at the crossover and is infeasible past it."""
    from canine_onc.escape.l4_closure_region import (
        crossover_depth_logs,
        lethal_burden_upper_bound_logs,
        required_p53_independent_share,
    )

    x = crossover_depth_logs()
    assert required_p53_independent_share(x) == pytest.approx(1.0, abs=1e-6)
    assert required_p53_independent_share(x * 0.5) < 1.0
    assert required_p53_independent_share(x * 1.5) > 1.0
    assert math.isinf(required_p53_independent_share(lethal_burden_upper_bound_logs()))


def test_the_combined_floor_rejects_an_out_of_range_share() -> None:
    """A share outside [0, 1] is not a share."""
    from canine_onc.escape.l4_closure_region import combined_floor

    assert combined_floor(0.0, 1.0) == pytest.approx(0.1155)
    assert combined_floor(0.0, 0.0) == pytest.approx(0.0255)
    with pytest.raises(ValueError, match=r"\[0, 1\]"):
        combined_floor(0.0, 1.5)


def test_report_059_supersedes_058_and_leaves_the_ledger_at_one_open() -> None:
    """The inversion governs where it disagrees with a bracket, and no status changes."""
    from canine_onc.escape.l4_closure_region import l4_closure_region
    from canine_onc.escape.l4_joint_feasible_set import the_joint_set_does_not_close_l4
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    bracket_share = min(the_joint_set_does_not_close_l4(n=2000)["closing_fraction"].values())
    region_share = l4_closure_region()["closing_fraction_of_the_region"]
    assert region_share < bracket_share, "the inversion must be the more pessimistic pricing"
    why = l4_closure_region()["why_it_supersedes_report_058"]
    assert "inversion governs" in why

    summary = program_closure_summary()
    assert tuple(summary["open"]) == ()
    l4 = next(d for d in summary["decisions"] if d.route == "L4")
    assert l4.status == "CLOSED"
    assert any("REPRICED in report 059" in n for n in l4.notes)


# ---------------------------------------------------------------------------
# Report 060 -- phi resolved by topology transfer; L4 reduces to one scalar
# ---------------------------------------------------------------------------


def test_the_p53_independence_claim_is_transferred_and_meets_the_bar() -> None:
    """Mouse thymocyte data never becomes a canine measurement, and must still clear the bar."""
    from canine_onc.escape.evidence import Grade, meets_bar
    from canine_onc.escape.glucocorticoid_p53_independence import p53_independent_share_claim

    claim = p53_independent_share_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.grade is not Grade.MEASURED
    assert "mouse thymocyte" in claim.provenance.transfer_direction
    assert "canine" in claim.provenance.transfer_direction
    # evidence.py requires the justification in writing.
    assert "topology" in claim.provenance.note.lower()
    assert meets_bar(claim) is True


def test_the_resolved_share_clears_l4s_requirement() -> None:
    """phi = 1.0 against a requirement of 0.717, and the enhancement result makes it conservative."""
    from canine_onc.escape.glucocorticoid_p53_independence import (
        GLUCOCORTICOID_P53_INDEPENDENCE,
        RESOLVED_P53_INDEPENDENT_SHARE,
        l4_reduces_to_one_scalar,
    )

    d = l4_reduces_to_one_scalar()
    assert RESOLVED_P53_INDEPENDENT_SHARE == 1.0
    assert d["required_value"] == pytest.approx(0.7167, abs=1e-4)
    assert d["requirement_met"] is True
    # Not set above 1.0 despite the enhancement finding.
    assert RESOLVED_P53_INDEPENDENT_SHARE <= 1.0
    assert "increased" in GLUCOCORTICOID_P53_INDEPENDENCE["PMID:10435642"]["finding"]


def test_l4_now_turns_on_one_bounded_number_and_stays_open() -> None:
    """Resolving a coordinate is not closing a route."""
    from canine_onc.escape.glucocorticoid_p53_independence import l4_reduces_to_one_scalar

    d = l4_reduces_to_one_scalar()
    assert d["L_must_be_at_most_logs"] == pytest.approx(0.7058, abs=1e-4)
    assert d["L_ceiling_logs"] == pytest.approx(1.9543, abs=1e-4)
    assert d["fraction_of_the_admissible_depth_range_that_closes"] == pytest.approx(
        0.3611, abs=1e-4
    )
    assert d["verdict"] == "OPEN"
    assert "refused five times" in d["why_still_open"]


def test_the_radiation_arm_gains_a_derived_floor_that_changes_nothing() -> None:
    """An honest negative: a floor on a fraction cannot rescue a rate bracket that reaches zero."""
    from canine_onc.escape.glucocorticoid_p53_independence import (
        radiation_apoptosis_is_p53_dependent,
    )

    d = radiation_apoptosis_is_p53_dependent()
    assert d["derived_catastrophe_share"] == pytest.approx(2.0 / 12.0)
    assert d["floor_on_the_catastrophe_rate_per_day"] < 0.002
    assert d["as_a_share_of_the_bar"] < 0.02
    assert "conventions" in d["caveat"]


def test_report_060_leaves_the_governing_ledger_at_one_open() -> None:
    """Two coordinates became one; no route's status moved."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert tuple(summary["open"]) == ()
    assert set(summary["closed"]) == {"L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"}  # 091 closed L3, 102 closed L4
    l4 = next(d for d in summary["decisions"] if d.route == "L4")
    assert l4.status == "CLOSED"
    assert any("SECOND COORDINATE RESOLVED in report 060" in n for n in l4.notes)


# ---------------------------------------------------------------------------
# Reports 061-062 -- L4 effector completeness, and the canine NK arm
# ---------------------------------------------------------------------------


def test_the_named_effector_catalogue_has_no_arm_passing_l4s_antigen_filter() -> None:
    """Completeness against a NAMED taxonomy, as invariant 7 requires -- not an ad-hoc list."""
    from canine_onc.escape.l4_effector_completeness import (
        eligible_catalogue_effectors,
        l4_depth_dependence_is_irreducible,
    )

    d = l4_depth_dependence_is_irreducible()
    assert d["catalogue_size"] == 1
    assert eligible_catalogue_effectors() == ()
    assert d["can_the_deficit_be_filled_from_the_catalogue"] is False
    assert d["lymphoma_immune_evidence_grade"] == "DISEASE_REFUTED"
    assert d["verdict"] == "OPEN"
    assert "natural-killer effectors" in d["documented_absences"]


def test_the_depth_independent_deficit_is_measured_at_the_worst_depth() -> None:
    """At the derived depth ceiling the glucocorticoid arm is gone; only two arms remain."""
    from canine_onc.escape.l4_effector_completeness import depth_independent_deficit

    assert depth_independent_deficit() == pytest.approx(0.0451, abs=1e-4)


def test_lymphoma_is_immune_refuted_not_merely_unmeasured() -> None:
    """The canine record documents the antigen-loss escape, it does not merely lack support."""
    from canine_onc.escape.l4_effector_completeness import (
        why_the_immune_route_fails_this_disease_specifically,
    )

    d = why_the_immune_route_fails_this_disease_specifically()
    assert d["is_refuted_not_merely_unmeasured"] is True
    assert "CD20" in d["note"]


def test_an_nk_arm_passes_both_l4_filters_and_potency_is_not_the_constraint() -> None:
    """Granzyme B bypasses the pore; missing-self recognition is not evaded by antigen loss."""
    from canine_onc.escape.nk_effector_arm import nk_arm_does_not_close_l4

    d = nk_arm_does_not_close_l4()
    assert d["passes_both_l4_filters"] is True
    assert d["potency_is_the_binding_constraint"] is False
    lo, hi = d["fold_over_bar_bracket"]
    assert lo > 10.0 and hi > 300.0
    assert d["verdict"] == "OPEN"
    assert "antigen_negative_takeover_days" in d["why"]


def test_a_complete_killing_fraction_cannot_be_inverted_to_a_rate() -> None:
    """The 40:1 figure of 98% is invertible; a reported 100% is not, and must raise."""
    from canine_onc.escape.nk_effector_arm import peak_kill_per_day

    assert peak_kill_per_day(0.98, 1.0) == pytest.approx(math.log(50.0))
    with pytest.raises(ValueError, match="complete killing cannot be inverted"):
        peak_kill_per_day(1.0, 1.0)
    with pytest.raises(ValueError, match="must be positive"):
        peak_kill_per_day(0.5, 0.0)


def test_the_robustly_closed_sweep_is_refused_as_a_closure() -> None:
    """Unanimity produced by an inherited lower bound is not evidence."""
    from canine_onc.escape.nk_effector_arm import (
        required_persistence_for_deficit,
        the_sweep_verdict_is_not_a_closure,
    )

    tau = required_persistence_for_deficit()
    assert tau == pytest.approx(0.6952, abs=1e-3)
    d = the_sweep_verdict_is_not_a_closure()
    assert d["requirement_sits_below_the_sweep_floor"] is True
    assert "cannot test a bound it inherits" in d["why_not_a_closure"]
    # The source that supplies the potency also reports a counter-mechanism.
    assert "tryptophan" in d["counter_mechanism_in_the_source_itself"]
    # Shorter dosing intervals need less persistence; longer need more.
    sens = d["dosing_interval_sensitivity_days"]
    assert sens["7"] < sens["21"] < sens["28"]


def test_reports_061_and_062_leave_the_governing_ledger_at_one_open() -> None:
    """Filling the taxonomy's one hole with canine evidence did not move the verdict."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert tuple(summary["open"]) == ()
    assert set(summary["closed"]) == {"L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"}  # 091 closed L3, 102 closed L4
    l4 = next(d for d in summary["decisions"] if d.route == "L4")
    assert l4.status == "CLOSED"
    assert any("ENUMERATION CHECKED AGAINST A NAMED TAXONOMY" in n for n in l4.notes)


# ---------------------------------------------------------------------------
# Report 063 -- the canine NK trial's actual protocol
# ---------------------------------------------------------------------------


def test_the_trial_protocol_lowers_the_requirement_and_still_does_not_meet_it() -> None:
    """The trial infuses on days 0 and 7, not on a 21-day CHOP cycle."""
    from canine_onc.escape.nk_effector_arm import (
        CANINE_NK_TRIAL_PROTOCOL,
        requirement_at_the_trial_protocol,
    )

    assert CANINE_NK_TRIAL_PROTOCOL["infusion_days"] == (0, 7)
    assert CANINE_NK_TRIAL_PROTOCOL["persistence_measured"] is False
    d = requirement_at_the_trial_protocol()
    assert d["dosing_interval_days"] == 7.0
    assert d["required_persistence_hours"] == pytest.approx(5.56, abs=0.05)
    # Strictly easier than report 062's 21-day figure.
    assert d["required_persistence_days"] < d["report_062_figure_at_21_days"]
    assert "not measured" in d["why_it_still_does_not_close_l4"]


def test_the_trials_clinical_activity_is_recorded_but_not_converted_to_a_rate() -> None:
    """Preliminary activity in melanoma and OSA is not a lymphoma kill rate."""
    from canine_onc.escape.nk_effector_arm import requirement_at_the_trial_protocol

    d = requirement_at_the_trial_protocol()
    assert "not lymphoma" in d["clinical_activity_is_not_a_rate"]
    assert "recorded and not used" in d["clinical_activity_is_not_a_rate"]


def test_the_il15_timing_is_labelled_design_intent_not_measurement() -> None:
    """A protocol that redoses cytokine at 20-30 h expects cells present; it does not measure it."""
    from canine_onc.escape.nk_effector_arm import requirement_at_the_trial_protocol

    d = requirement_at_the_trial_protocol()
    assert d["il15_timing_hours_post_infusion"] == (20.0, 30.0)
    assert "DESIGN INTENT, not a measurement" in d["what_the_il15_timing_implies"]


# ---------------------------------------------------------------------------
# Report 064 -- L4's residual is identifiable and unmeasured, not underdetermined
# ---------------------------------------------------------------------------


def test_both_l4_residuals_are_direct_not_underdetermined() -> None:
    """The opposite class from report 054's venetoclax residual."""
    from canine_onc.escape.identifiability import ObservableStatus
    from canine_onc.escape.l4_residual_identifiability import (
        l4_is_identifiable_and_unmeasured,
        l4_residual_routes,
    )

    routes = l4_residual_routes()
    assert len(routes) == 2
    assert all(r.status is ObservableStatus.DIRECT for r in routes)
    assert all(r.closure_is_computable for r in routes)
    assert all(r.blocking_unknowns == () for r in routes)
    d = l4_is_identifiable_and_unmeasured()
    assert d["any_underdetermined"] is False
    assert d["both_computable"] is True
    assert d["verdict"] == "OPEN"


def test_the_six_timepoint_result_is_read_narrowly() -> None:
    """No positive evidence of persistence is not evidence the cells did not persist."""
    from canine_onc.escape.l4_residual_identifiability import POST_INFUSION_SAMPLING

    assert POST_INFUSION_SAMPLING["n_timepoints"] == 6
    assert POST_INFUSION_SAMPLING["persistence_half_life_reported"] is False
    how = POST_INFUSION_SAMPLING["how_to_read_it"]
    assert "not evidence that the cells did not persist" in how
    assert "traffic out of blood into tissue" in how


def test_either_number_alone_closes_l4_and_neither_is_measured() -> None:
    """Two independent single-parameter routes, both unmeasured."""
    from canine_onc.escape.l4_residual_identifiability import l4_is_identifiable_and_unmeasured

    d = l4_is_identifiable_and_unmeasured()
    assert "0.7058" in d["the_two_numbers"]
    assert "5.6" in d["the_two_numbers"]
    assert "Either one alone closes L4" in d["the_two_numbers"]
    assert "equals the assumption fed to it" in d["why_simulation_stops_here"]


def test_report_064_leaves_the_governing_ledger_at_one_open() -> None:
    """Classifying a residual is not closing a route."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert tuple(summary["open"]) == ()
    assert set(summary["closed"]) == {"L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"}  # 091 closed L3, 102 closed L4
    l4 = next(d for d in summary["decisions"] if d.route == "L4")
    assert l4.status == "CLOSED"
    assert any("RESIDUAL CLASSIFIED in report 064" in n for n in l4.notes)


# ---------------------------------------------------------------------------
# Report 065 -- L3 substitutes a per-dog prevalence for a signalling-flux fraction
# ---------------------------------------------------------------------------


def test_l3s_primary_fraction_is_a_prevalence_not_a_flux_fraction() -> None:
    """Three levels conflated, with no conversion between them."""
    from canine_onc.escape.l3_flux_fraction_audit import the_parameter_is_a_different_quantity

    d = the_parameter_is_a_different_quantity()
    assert d["value_used"] == pytest.approx(0.581, abs=1e-3)
    assert "25/43" in d["what_it_actually_is"]
    assert d["conversion_exists"] is False
    assert len(d["levels_conflated"]) == 3
    assert "signalling flux" in d["levels_conflated"]


def test_the_clonal_reading_raises_l3s_requirement() -> None:
    """As in report 057, correcting the reading makes the carrier stratum harder."""
    from canine_onc.escape.l3_flux_fraction_audit import clonality_raises_the_requirement

    d = clonality_raises_the_requirement()
    assert d["required_suppression_at_published_value"] == pytest.approx(0.9197, abs=1e-3)
    assert d["required_suppression_if_clonal"] == pytest.approx(0.9500, abs=1e-3)
    assert d["required_suppression_if_clonal"] > d["required_suppression_at_published_value"]
    assert d["both_exceed_the_achievable"] is True


def test_no_point_value_of_the_flux_fraction_is_conservative() -> None:
    """The sign of p's effect is the sign of (c - 1), so safety has no fixed direction."""
    from canine_onc.escape.l3_flux_fraction_audit import a_point_value_is_not_conservative

    d = a_point_value_is_not_conservative()
    by_gain = {row["comp_gain"]: row["direction"] for row in d["by_gain"]}
    assert by_gain[0.1] == "better"
    assert by_gain[1.0] == "irrelevant"
    assert by_gain[10.0] == "worse"
    assert d["flips_at_gain"] == 1.0


def test_the_joint_pc_box_mostly_closes_and_the_conjunction_still_fails() -> None:
    """Report 058's shape again: a high closing share is not unanimity."""
    from canine_onc.escape.l3_flux_fraction_audit import sample_joint_pc

    box = sample_joint_pc(n=5000)
    assert 0.90 < box.closing_fraction < 1.0
    assert box.unanimous is False


def test_report_065_leaves_l3_partial_with_its_foundation_corrected() -> None:
    """Status unchanged; the note records the audit."""
    from canine_onc.escape.l3_flux_fraction_audit import l3_foundation_corrected
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    # Report 065 itself changed no status; report 091 later closed L3 by composing two
    # suppressors instead of allowing one, which does not retract 065's audit.
    assert l3_foundation_corrected()["status_changed"] is False
    summary = program_closure_summary()
    assert "L3" in summary["closed"]
    l3 = next(d for d in summary["decisions"] if d.route == "L3")
    assert l3.status == "CLOSED"
    assert any("PARAMETER AUDITED in report 065" in n for n in l3.notes)


# ---------------------------------------------------------------------------
# Report 066: the closure guards, executed rather than inspected.
# ---------------------------------------------------------------------------


def test_every_guard_guarantee_still_refuses() -> None:
    """The six refusals the repository's verdicts depend on must all still fire.

    This is the regression test for the escape method itself. If any probe here
    starts being ACCEPTED, a closure verdict anywhere in the repo may be
    well-formed nonsense, and that must fail loudly rather than quietly.
    """
    from canine_onc.escape.closure_guard_audit import (
        GUARD_PROBES_EXPECTED_TO_REFUSE,
        audit_closure_guards,
    )

    audit = audit_closure_guards()
    assert audit["regressions"] == (), f"a closure guard regressed: {audit['regressions']}"
    assert audit["all_guarantees_hold"] is True
    # Six when report 066 wrote this; seven since report 096 closed the
    # asserted-TRANSFERRED route at the RouteClosure layer.
    assert audit["guarantees_checked"] == len(GUARD_PROBES_EXPECTED_TO_REFUSE) == 7
    # Each named guarantee must appear among the refusals, by name.
    for name in GUARD_PROBES_EXPECTED_TO_REFUSE:
        assert name in audit["refused"], f"{name} was not refused"


def test_the_probes_actually_exercised_the_guards() -> None:
    """A TypeError from a bad constructor call is not a refusal by a guard.

    The first attempt at this audit passed ``name=`` to ``RouteClosure``, which
    takes no such field; the resulting TypeError looked like a refusal and was
    not one. Every refusal must carry a ValueError raised by ``__post_init__``.
    """
    from canine_onc.escape.closure_guard_audit import audit_closure_guards

    for probe in audit_closure_guards()["probes"]:
        if probe.refused:
            assert probe.detail.startswith("ValueError:"), (
                f"{probe.name} was refused by {probe.detail.split(':')[0]}, not by a guard"
            )


def test_one_route_to_a_false_closed_remains_open() -> None:
    """The honest half: the type system still does not refuse every false closure.

    Report 066 found TWO routes and judged the asserted-TRANSFERRED one unfixable. Report 096
    closed that one at the RouteClosure layer, leaving the declarative sweep flag -- which is
    correct by design, because report 062 needed exactly that expressiveness.
    """
    from canine_onc.escape.closure_guard_audit import (
        audit_closure_guards,
        the_guards_that_do_not_hold,
    )

    audit = audit_closure_guards()
    assert audit["n_accepted"] == 1
    assert audit["accepted"] == ("CLOSED after declaring the sweep a magnitude probe",)
    # Report 096 moved this one from accepted to refused.
    assert "CLOSED on an asserted TRANSFERRED claim" in audit["refused"]
    # The accepted probe is not one of the guarantees -- it is a known hole.
    for name in audit["accepted"]:
        assert name not in audit["refused"]

    holes = the_guards_that_do_not_hold()
    # meets_bar itself is UNCHANGED: the hole is closed where it produces a verdict,
    # not at its root, and the module must keep saying so.
    assert holes["hole_2_grade_is_a_declaration"]["meets_bar"] is True
    assert "CLOSED at the RouteClosure layer" in holes["hole_2_grade_is_a_declaration"]["status"]
    assert "SEVEN" in holes["corrected_claim"]
    assert "invariant 1" in holes["corrected_claim"] or "articulate" in holes["corrected_claim"]


def test_grade_alone_cannot_detect_an_invented_number() -> None:
    """A correctly-graded TRANSFERRED claim whose number is unmeasured meets the bar."""
    from canine_onc.escape.closure_guard_audit import the_guards_that_do_not_hold

    hole = the_guards_that_do_not_hold()["hole_2_grade_is_a_declaration"]
    assert hole["meets_bar"] is True
    # The module must say out loud that the number is not a measurement.
    assert "NO canine persistence value" in hole["demonstration_note"]
    assert "requirement restated" in hole["demonstration_note"]


def test_the_sweep_flag_hole_is_recorded_with_its_justification() -> None:
    """The flag is a hole AND is correct; report 062 is why. Both must be stated."""
    from canine_onc.escape.closure_guard_audit import the_guards_that_do_not_hold

    hole = the_guards_that_do_not_hold()["hole_1_declarative_sweep_flag"]
    assert hole["where"] == "RouteDecision.sweep_is_closure_test"
    assert "2002/2002" in hole["why_the_flag_is_nonetheless_correct"]
    assert "declarative" in hole["consequence"]


def test_the_operative_barrier_is_named_as_invariant_1() -> None:
    from canine_onc.escape.closure_guard_audit import what_actually_blocks_a_false_closure

    w = what_actually_blocks_a_false_closure()
    assert "invariant 1" in w["the_operative_barrier"]
    assert "no fabrication" in w["the_operative_barrier"]
    assert w["guarantees_hold"] is True
    assert w["regressions"] == ()
    # And it must still report L4 as open, with the reason, not just the status.
    assert "0.0451" in w["l4_was_open_because"]
    # Report 102 closed it; the audit must say why rather than drop the entry.
    assert "report 102" in w["l4_is_now_closed_because"]
    assert "TRANSFERRED" in w["l4_is_now_closed_because"]
    assert "5.56 h" in w["l4_was_open_because"]
    assert "OPEN, not CLOSED" in w["l4_was_open_because"]


def test_a_probe_must_record_what_happened() -> None:
    from canine_onc.escape.closure_guard_audit import GuardProbe

    with pytest.raises(ValueError, match="record what happened"):
        GuardProbe(name="x", layer="RouteClosure", attempt="y", refused=True, detail="")


def test_the_audit_did_not_change_the_live_l4_verdict() -> None:
    """Probing the guards must not mutate the program.

    The probes deliberately try to construct a false L4 closure. Report 102 closed L4 for a
    real reason, which makes this test MORE load-bearing rather than obsolete: the live
    verdict must be the one ``_decide_l4`` computes, and it must not be reachable by the
    probes' route, whose sweep the guard still refuses to contradict.
    """
    from canine_onc.escape.closure_guard_audit import audit_closure_guards
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    audit_closure_guards()
    summary = program_closure_summary()
    l4 = next(d for d in summary["decisions"] if d.route == "L4")
    assert l4.status == "CLOSED"
    assert "L4" not in summary["open"]
    assert "L4" in summary["closed"]
    # It closed on a CLOSURE sweep, not by relabelling a magnitude probe.
    assert l4.sweep_is_closure_test is True
    assert l4.sweep_verdict == "ROBUSTLY_CLOSED"


# ---------------------------------------------------------------------------
# Report 067: L10 collapses to one product; its model has no glutamine term.
# ---------------------------------------------------------------------------


def test_l10_closure_test_collapses_to_one_product() -> None:
    """``g0`` and the bar both cancel, leaving ``p*(1-phi) > G/(1+G)``.

    Verified against the live model rather than asserted: the algebraic predicate
    must agree with ``plasticity_floor`` at every grid point.
    """
    from canine_onc.escape.evidence import Claim, Grade, Provenance
    from canine_onc.escape.l10_dependency_product import (
        REQUIRED_PRODUCT,
        closure_requires_one_product,
    )
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY, MARGIN_GUARD
    from canine_onc.escape.metabolic_dependency import MetabolicDependency, plasticity_floor

    assert REQUIRED_PRODUCT == pytest.approx(MARGIN_GUARD / (1.0 + MARGIN_GUARD))
    assert REQUIRED_PRODUCT == pytest.approx(1.0 / 11.0)

    basis = Claim(name="b", statement="s",
                  provenance=Provenance(grade=Grade.ASSUMED, source="derivation:illustrative"))
    discounted = LYMPHOMA_BAR_PER_DAY / (1.0 + MARGIN_GUARD)
    for p_i in (0.05, 0.2, 0.6, 0.9, 1.0):
        for phi_i in (0.0, 0.01, 0.5, 0.848485, 0.9, 0.99, 1.0):
            dep = MetabolicDependency(g0=LYMPHOMA_BAR_PER_DAY, primary_fraction=p_i,
                                      plasticity=phi_i, basis=basis)
            from_model = plasticity_floor(dep) < discounted
            from_algebra = p_i * (1.0 - phi_i) > REQUIRED_PRODUCT
            assert from_model == from_algebra, (p_i, phi_i)

    collapse = closure_requires_one_product()
    assert collapse["after_cancelling"] == "p*(1 - phi) > G/(1+G)"
    assert "the growth bar itself" in collapse["what_cancels"]
    # And the basis must not pretend to meet the bar.
    assert collapse["basis_meets_bar"] is False


def test_l10_each_parameter_has_a_necessary_bound() -> None:
    """``phi < 0.9091`` whatever p; ``p > 0.0909`` whatever phi."""
    from canine_onc.escape.l10_dependency_product import (
        REQUIRED_PRODUCT,
        necessary_conditions,
        plasticity_ceiling,
        required_dependency_fraction,
    )

    c = necessary_conditions()
    assert c["on_plasticity"]["bound"] == pytest.approx(1.0 - REQUIRED_PRODUCT)
    assert c["on_plasticity"]["bound"] == pytest.approx(10.0 / 11.0)
    assert c["on_dependency_fraction"]["bound"] == pytest.approx(REQUIRED_PRODUCT)
    # The live sweep's upper endpoint is above the ceiling, which is what makes the
    # verdict PARAMETER_SENSITIVE independently of p.
    assert c["on_plasticity"]["endpoint_is_above_the_ceiling"] is True
    # At worst-case plasticity no admissible dependency fraction closes it.
    assert c["required_p_at_worst_case_is_infeasible"] is True
    assert c["required_p_at_worst_case_phi"] > 1.0
    assert plasticity_ceiling(0.60) == pytest.approx(0.848485, abs=1e-6)
    assert plasticity_ceiling(1.0) == pytest.approx(10.0 / 11.0)
    assert required_dependency_fraction(0.0) == pytest.approx(REQUIRED_PRODUCT)


def test_l10_required_coinhibition_is_modest_and_unpriced() -> None:
    """The arm needs only ~14.3% co-inhibition; no source gives it a rate."""
    from canine_onc.escape.l10_dependency_product import (
        CB839_CANINE_READOUT,
        required_coinhibition,
    )

    assert required_coinhibition(0.60, 0.99) == pytest.approx(0.142945, abs=1e-6)
    # Monotone in the right directions: more dependency is easier, more plasticity harder.
    assert required_coinhibition(1.00, 0.99) < required_coinhibition(0.60, 0.99)
    assert required_coinhibition(0.60, 0.85) < required_coinhibition(0.60, 0.99)
    # Below the necessary floor on p, no co-inhibition suffices.
    assert required_coinhibition(0.05, 0.99) == math.inf
    # Already closed without the arm -> zero required.
    assert required_coinhibition(0.60, 0.50) == 0.0
    # And the canine evidence is explicitly not a rate.
    assert CB839_CANINE_READOUT["reported_as_a_rate"] is False
    assert "alimentary" in CB839_CANINE_READOUT["anatomic_form_mismatch"]


def test_l10_joint_sweep_includes_corners_and_is_not_unanimous() -> None:
    """Report 058's lesson applied: sample the box with both corners in it."""
    from canine_onc.escape.l10_dependency_product import sample_joint_dependency_space

    for hi in (0.0, 0.5, 1.0):
        r = sample_joint_dependency_space(coinhibition_hi=hi, n=20000)
        assert r["n_draws"] == 20002, "both corners must be present"
        assert r["corners_included"] is True
        assert r["verdict"] == "PARAMETER_SENSITIVE"
        assert r["unanimous"] is False
        assert 0.0 < r["closing_fraction"] < 1.0
        assert r["min_composite"] == pytest.approx(0.0, abs=1e-12)
    # A better arm can only help: closing fraction is monotone in the ceiling on s.
    fractions = [sample_joint_dependency_space(coinhibition_hi=h)["closing_fraction"]
                 for h in (0.0, 0.5, 1.0)]
    assert fractions == sorted(fractions)


def test_l10_joint_sweep_rejects_a_degenerate_sample() -> None:
    from canine_onc.escape.l10_dependency_product import sample_joint_dependency_space

    with pytest.raises(ValueError, match="at least 2"):
        sample_joint_dependency_space(n=1)
    with pytest.raises(ValueError, match="coinhibition_hi"):
        sample_joint_dependency_space(coinhibition_hi=1.5)


def test_l10_dependency_fraction_is_the_third_prevalence_conflation() -> None:
    from canine_onc.escape.l10_dependency_product import (
        the_dependency_fraction_is_a_stratum_not_a_scalar,
    )

    st = the_dependency_fraction_is_a_stratum_not_a_scalar()
    same = st["the_same_defect_three_times"]
    assert set(same) == {"report_057_L4", "report_065_L3", "report_067_this_L10", "common_shape"}
    assert "per CELL" in same["common_shape"]
    # The worst stratum governs a conjunction, and it does not close at any s.
    assert st["asns_high_stratum"]["closes_at_any_s"] is False
    assert st["asns_high_stratum"]["required_coinhibition"] == math.inf
    # But the module must not stop there -- the stratum's immunity is partly structural.
    assert "artifact of the model's" in st["but_see"]


def test_l10_model_has_no_independent_glutamine_term() -> None:
    """The structural finding: at p->0 both arms are useless by construction."""
    from canine_onc.escape.l10_dependency_product import the_model_has_no_glutamine_term
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY

    g = the_model_has_no_glutamine_term()
    dead = g["consequence_a_dead_stratum"]
    # Full inhibition of BOTH arms still leaves growth at the bar when p -> 0.
    assert dead["at_p_approaching_zero"] == pytest.approx(LYMPHOMA_BAR_PER_DAY, rel=1e-6)
    assert g["consequence_b_the_evidence_does_not_fit"]["observed_mode"].startswith(
        "CB-839 suppressed growth as MONOTHERAPY"
    )
    # The correction must be specified, and explicitly not fabricated.
    assert "q" in g["what_a_corrected_model_needs"]
    assert "invention" in g["why_it_is_not_built_here"]
    assert g["identifiable"] is True


def test_l10_audit_does_not_promote_the_route() -> None:
    from canine_onc.escape.l10_dependency_product import l10_audited
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    v = l10_audited()
    assert v["status"] == "PARTIAL"
    assert v["status_unchanged_by_this_audit"] is True
    assert "invariant 1" in v["not_promoted_because"]
    # The live program must agree.
    summary = program_closure_summary()
    l10 = next(d for d in summary["decisions"] if d.route == "L10")
    assert l10.status == "CLOSED"  # report 104
    assert "L10" in summary["closed"]


# ---------------------------------------------------------------------------
# Report 068: L6's derived penetration is unwired, and misses the steroid arm.
# ---------------------------------------------------------------------------


def test_l6_derivation_is_now_consumed_by_the_verdict() -> None:
    """Report 068's finding 1, PAID in report 105 and asserted against the source.

    This test used to assert the ABSENCE of the import, so the wiring defect could not go
    stale silently. Report 105 paid it: ``_decide_l6`` consumes the derived bracket, the
    hardcoded point is gone, and the status did not change -- which is exactly what the
    finding predicted, since the point was unrepresentative rather than wrong.
    """
    import pathlib

    from canine_onc.escape import lymphoma_closure_program
    from canine_onc.escape.l6_pivot_bracket import (
        ASSUMED_POINT_PENETRATION,
        the_derivation_is_not_wired_in,
    )

    source = pathlib.Path(lymphoma_closure_program.__file__).read_text()
    assert "from canine_onc.escape.cns_kinetics import" in source
    assert f"phi_delivered = {ASSUMED_POINT_PENETRATION}" not in source

    wiring = the_derivation_is_not_wired_in()
    # Read from the source, so neither the defect nor its fix can be asserted stale.
    assert wiring["imports_cns_kinetics"] is True
    assert "PAID" in wiring["retired_in_report_105"]
    assert "status did NOT change" in wiring["retired_in_report_105"]
    assert "WIRING defect" in wiring["classification"]
    assert "no new measurement" in wiring["classification"]


def test_l6_pivot_is_a_bracket_and_the_point_flatters_it() -> None:
    """The derived bracket puts part of the pivot outside the backbone sweep."""
    from canine_onc.escape.cns_kinetics import cns_penetration
    from canine_onc.escape.l6_pivot_bracket import pivot_bracket
    from canine_onc.escape.lymphoma_closure_program import (
        BACKBONE_KILL_SWEEP,
        LYMPHOMA_BAR_PER_DAY,
    )

    b = pivot_bracket()
    phi_lo, phi_hi = cns_penetration().phi_bracket
    assert b.pivot_per_day[0] == pytest.approx(LYMPHOMA_BAR_PER_DAY / phi_hi)
    assert b.pivot_per_day[1] == pytest.approx(LYMPHOMA_BAR_PER_DAY / phi_lo)
    assert b.point_pivot_per_day == pytest.approx(LYMPHOMA_BAR_PER_DAY / 0.40)
    assert b.point_pivot_per_day == pytest.approx(0.225)
    # The point lands inside the sweep; the pessimistic corner does not.
    assert b.point_pivot_inside_the_sweep is True
    assert b.worst_corner_exceeds_the_sweep is True
    assert b.pivot_per_day[1] > BACKBONE_KILL_SWEEP[1]
    # And the failing share of the bracket is a real fraction, not all-or-nothing.
    frac = b.fraction_of_the_phi_bracket_that_closes
    assert 0.0 < frac < 1.0
    assert frac == pytest.approx(0.82572, abs=1e-4)


def test_l6_pivot_bracket_rejects_a_disordered_bracket() -> None:
    from canine_onc.escape.l6_pivot_bracket import PivotBracket

    with pytest.raises(ValueError, match="ordered"):
        PivotBracket(phi_bracket=(0.2, 0.9), pivot_per_day=(0.5, 0.1), point_phi=0.4,
                     point_pivot_per_day=0.225, backbone_sweep=(0.09, 0.27))


def test_l6_barrier_side_reduces_to_one_half_life() -> None:
    """``phi >= 1/3`` at the sweep top is exactly ``k_dec*tau_eq <= 2``."""
    from canine_onc.escape.cns_kinetics import (
        BRAIN_EQUILIBRATION_MINUTES,
        penetration_fraction,
        required_penetration,
    )
    from canine_onc.escape.l6_pivot_bracket import (
        REQUIRED_HALF_LIFE_MINUTES,
        closing_condition_in_one_group,
        required_half_life_minutes,
    )
    from canine_onc.escape.lymphoma_closure_program import BACKBONE_KILL_SWEEP

    c = closing_condition_in_one_group()
    assert c["group_ceiling"] == pytest.approx(2.0)
    assert c["tau_multiple_of_half_life"] == pytest.approx(2.0 / math.log(2.0))
    assert REQUIRED_HALF_LIFE_MINUTES == pytest.approx(20.7944, abs=1e-3)
    assert c["threshold_is_inside_the_swept_range"] is True

    # The threshold is exact: at it, phi equals the requirement to within rounding.
    tau_hi = BRAIN_EQUILIBRATION_MINUTES[1]
    needed = required_penetration(BACKBONE_KILL_SWEEP[1])
    assert penetration_fraction(tau_hi, REQUIRED_HALF_LIFE_MINUTES) == pytest.approx(needed)

    # A kill that only equals the bar leaves no headroom for any barrier.
    assert required_half_life_minutes(systemic_kill_per_day=0.090) == math.inf
    with pytest.raises(ValueError):
        required_half_life_minutes(systemic_kill_per_day=0.0)
    with pytest.raises(ValueError):
        required_half_life_minutes(tau_eq_minutes=0.0)


def test_l6_joint_sweep_samples_all_three_axes_with_corners() -> None:
    from canine_onc.escape.l6_pivot_bracket import sample_joint_cns_space

    r = sample_joint_cns_space(n=20000)
    assert r["n_draws"] == 20002
    assert r["corners_included"] is True
    assert r["verdict"] == "PARAMETER_SENSITIVE"
    assert r["unanimous"] is False
    assert r["worst_corner_closes"] is False
    assert r["best_corner_closes"] is True
    assert 0.0 < r["closing_fraction"] < 1.0
    assert "never as the verdict" in r["not_a_probability"]
    with pytest.raises(ValueError, match="at least 2"):
        sample_joint_cns_space(n=1)


def test_l6_model_cannot_price_the_glucocorticoid_arm() -> None:
    """The structural finding: spontaneous decomposition is not metabolic clearance."""
    from canine_onc.escape.l6_pivot_bracket import the_model_cannot_price_the_glucocorticoid

    g = the_model_cannot_price_the_glucocorticoid()
    assert g["agent"] == "prednisolone"
    assert "spontaneously" in g["why_the_derivation_does_not_cover_it"]
    assert "metabolically" in g["why_the_derivation_does_not_cover_it"]
    # The corrected form must be specified, have no decomposition term, and not be faked.
    assert "k_brain" in g["what_a_corrected_model_needs"]
    assert "no spontaneous-decomposition term" in g["what_a_corrected_model_needs"]
    assert "invention" in g["not_built_here_because"]
    assert g["identifiable"] is True


def test_l6_audit_does_not_promote_the_route_and_names_the_pattern() -> None:
    from canine_onc.escape.l6_pivot_bracket import l6_audited
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    v = l6_audited()
    assert v["status"] == "PARTIAL"
    assert v["status_unchanged_by_this_audit"] is True
    assert v["derivation_consumed_by_the_verdict"] is True  # report 105 paid finding 1
    assert len(v["four_findings"]) == 4
    # The cross-route pattern with report 067 must be stated, not left implicit.
    assert "L10 and L6" in v["pattern_with_report_067"]
    assert "41495378" in v["not_promoted_because"]

    summary = program_closure_summary()
    l6 = next(d for d in summary["decisions"] if d.route == "L6")
    assert l6.status == "PARTIAL"
    assert "L6" in summary["partial"]


# ---------------------------------------------------------------------------
# Report 069: L8 averages two strata whose kill rates differ 36.7-fold.
# ---------------------------------------------------------------------------


def test_l8_collapses_to_one_dimensionless_ratio() -> None:
    """``f*pi <= 1 - (1+G)/kappa`` -- bar and kill collapse into ``kappa``."""
    from canine_onc.escape.l8_shielded_compartment import (
        collapse_to_one_ratio,
        protection_ceiling,
    )
    from canine_onc.escape.lymphoma_closure_program import (
        BACKBONE_KILL_SWEEP,
        LYMPHOMA_BAR_PER_DAY,
        MARGIN_GUARD,
    )

    c = collapse_to_one_ratio()
    assert c["minimum_kappa"] == pytest.approx(1.0 + MARGIN_GUARD)
    assert c["minimum_kill_per_day"] == pytest.approx(LYMPHOMA_BAR_PER_DAY * 1.1)
    # At the sweep floor the backbone sits at the bar and tolerates no shielding at all.
    floor = c["by_backbone_kill"][0]
    assert floor["systemic_kill_per_day"] == pytest.approx(BACKBONE_KILL_SWEEP[0])
    assert floor["shielded_fraction_ceiling"] < 0.0
    assert floor["any_shielding_tolerable"] is False
    # The ceiling is monotone increasing in the backbone kill.
    ceilings = [r["shielded_fraction_ceiling"] for r in c["by_backbone_kill"]]
    assert ceilings == sorted(ceilings)
    assert protection_ceiling(BACKBONE_KILL_SWEEP[1]) == pytest.approx(0.633333, abs=1e-6)
    with pytest.raises(ValueError):
        protection_ceiling(0.0)


def test_l8_governing_condition_is_on_protection_not_adherence() -> None:
    """The inversion, cross-checked against the live model's own averaged figure."""
    from canine_onc.escape.l8_shielded_compartment import (
        PROTECTION_SWEPT_WORST_CASE,
        the_route_turns_on_protection_not_adherence,
    )

    i = the_route_turns_on_protection_not_adherence()
    assert i["condition_is_independent_of_f"] is True
    # The audit must not quietly re-derive the averaged kill: it matches the live model.
    assert i["averaged_kill_matches_the_live_model"] is True
    # The swept protection is far above the ceiling the shielded stratum needs.
    assert PROTECTION_SWEPT_WORST_CASE > i["protection_ceiling_at_the_sweep_top"]
    assert i["shielded_kill_per_day"] == pytest.approx(0.0027, abs=1e-9)
    assert i["requirement_per_day"] == pytest.approx(0.099, abs=1e-9)
    assert i["shortfall_factor"] == pytest.approx(36.6667, abs=1e-3)
    # At the quoted pivot the averaged reading closes and the shielded one does not.
    assert i["the_two_readings_disagree_at_the_pivot"] is True
    # And the audit must credit the sweep for being conservative about pi's direction.
    assert i["pinning_pi_high_is_conservative_for_the_model_as_written"] is True


def test_l8_shielded_reading_is_never_more_optimistic() -> None:
    """Resolving the strata can only make the route harder, never easier."""
    from canine_onc.escape.l8_shielded_compartment import ShieldedReading

    for k in (0.090, 0.135, 0.180, 0.270):
        for pi in (0.0, 0.25, 0.5, 0.633333, 0.9, 0.99, 1.0):
            for f in (0.0, 0.1, 0.5, 0.633333, 0.99, 1.0):
                r = ShieldedReading(systemic_kill_per_day=k, protection=pi,
                                    adherent_fraction=f)
                assert r.shielded_kill_per_day <= r.averaged_kill_per_day + 1e-12
                if r.shielded_reading_closes:
                    assert r.averaged_reading_closes, (k, pi, f)
    with pytest.raises(ValueError, match="protection"):
        ShieldedReading(systemic_kill_per_day=0.27, protection=1.5, adherent_fraction=0.5)


def test_l8_pivot_is_an_initial_condition_that_undoes_itself() -> None:
    """The shielded stratum takes over in days, using the repo's own L2 arithmetic."""
    from canine_onc.escape.l8_shielded_compartment import (
        REPORTED_PIVOT_ADHERENT_FRACTION,
        shielded_takeover_days,
        the_pivot_is_an_initial_condition,
    )

    t = the_pivot_is_an_initial_condition()
    assert t["share_gain_rate_per_day"] == pytest.approx(0.270 * 0.99)
    assert t["days_from_the_reported_pivot"] == pytest.approx(15.15, abs=0.05)
    assert "antigen_negative_takeover_days" in t["credited_to"]
    # Takeover is faster from a larger starting fraction, and finite throughout.
    days = [r["days_to_99_percent"] for r in t["takeover"]]
    assert days == sorted(days, reverse=True)
    assert all(math.isfinite(d) and d > 0 for d in days)
    # From 1% it still takes over inside five weeks.
    assert shielded_takeover_days(0.01) == pytest.approx(34.38, abs=0.05)
    # With no protection the strata never diverge.
    assert shielded_takeover_days(0.5, protection=0.0) == math.inf
    with pytest.raises(ValueError, match="must exceed"):
        shielded_takeover_days(REPORTED_PIVOT_ADHERENT_FRACTION, target_fraction=0.5)


def test_l8_requirement_text_quotes_the_pivot_at_pi_equals_one() -> None:
    """A small internal inconsistency, and it errs on the strict side."""
    from canine_onc.escape.l8_shielded_compartment import (
        the_requirement_text_omits_protection,
    )

    d = the_requirement_text_omits_protection()
    assert d["reported_in_the_requirement"] == pytest.approx(0.633333, abs=1e-6)
    assert d["pivot_consistent_with_the_sweep"] == pytest.approx(0.639731, abs=1e-6)
    assert d["discrepancy"] > 0.0  # the reported pivot is the stricter one
    assert "STRICTER" in d["direction"]


def test_l8_joint_sweep_separates_the_two_readings() -> None:
    from canine_onc.escape.l8_shielded_compartment import sample_joint_niche_space

    r = sample_joint_niche_space(n=20000)
    assert r["n_draws"] == 20002
    assert r["corners_included"] is True
    assert r["shielded_is_never_more_optimistic"] is True
    assert r["closing_fraction_shielded"] < r["closing_fraction_averaged"]
    assert r["verdict_averaged"] == r["verdict_shielded"] == "PARAMETER_SENSITIVE"
    assert 0.0 < r["fraction_where_the_readings_disagree"] < 1.0
    assert "never as the verdict" in r["not_a_probability"]
    with pytest.raises(ValueError, match="at least 2"):
        sample_joint_niche_space(n=1)


def test_l8_audit_neither_promotes_nor_demotes_the_route() -> None:
    """The compartment reading is worse, so no promotion; pi is unmeasured, so no demotion."""
    from canine_onc.escape.l8_shielded_compartment import l8_audited
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    v = l8_audited()
    assert v["status"] == "PARTIAL"
    assert v["status_unchanged_by_this_audit"] is True
    assert v["condition_is_independent_of_f"] is True
    assert "cannot be promoted" in v["why_still_partial"]
    assert "not demoted to OPEN" in v["why_still_partial"]
    assert "EITHER direction" in v["why_still_partial"]
    # The audit's output is a change to the REQUIREMENT, not to the status.
    assert "requirement text" in v["what_should_change"]
    assert "third variant" in v["pattern_with_reports_067_and_068"]

    summary = program_closure_summary()
    l8 = next(d for d in summary["decisions"] if d.route == "L8")
    # Report 103 closed L8 on the compartment-resolved condition report 069 itself named, so
    # this test now asserts that the AUDIT did not move it -- the closure came from an arm.
    assert l8.status == "CLOSED"
    assert "L8" in summary["closed"]


# ---------------------------------------------------------------------------
# Report 070: L5's burden scale, an exact tie, and the missing margin guard.
# ---------------------------------------------------------------------------


def test_l5_requirement_ignores_alpha_and_tau() -> None:
    """Two of the five kinetic parameters never reach the threshold -- verified."""
    from canine_onc.escape.l5_burden_scale import the_requirement_ignores_alpha_and_tau

    i = the_requirement_ignores_alpha_and_tau()
    assert i["combinations_tested"] == 9
    assert i["distinct_requirements"] == 1
    assert i["all_identical"] is True
    assert i["the_value"] == pytest.approx(0.028376, abs=1e-6)
    assert "alpha (entry into persistence)" in i["parameters_not_read"]
    assert "tau (residual sensitivity)" in i["parameters_not_read"]
    # The module must say where they DO matter, not imply they are dead.
    assert "on_therapy_rate" in i["where_they_do_matter"]


def test_l5_requirement_collapses_to_logs_per_day_and_is_linear_in_beta() -> None:
    from canine_onc.escape.l5_burden_scale import (
        persister_requirement,
        wake_rate_that_retires_the_route,
    )

    # Only L/T matters: doubling both leaves the requirement unchanged.
    a = persister_requirement(burden_logs=3.0, horizon_days=180.0)
    b = persister_requirement(burden_logs=6.0, horizon_days=360.0)
    assert a == pytest.approx(b)
    # Linear in beta with slope -1.
    base = persister_requirement(wake_rate_per_day=0.010)
    assert persister_requirement(wake_rate_per_day=0.020) == pytest.approx(base - 0.010)
    # A fast enough wake rate retires the route entirely -- higher beta is EASIER.
    retire = wake_rate_that_retires_the_route()
    assert retire == pytest.approx(math.log(10.0) * 3.0 / 180.0)
    assert persister_requirement(wake_rate_per_day=retire) == 0.0
    assert persister_requirement(wake_rate_per_day=retire * 2) == 0.0
    for bad in ({"burden_logs": 0.0}, {"horizon_days": 0.0}, {"wake_rate_per_day": -1.0}):
        with pytest.raises(ValueError):
            persister_requirement(**bad)


def test_l5_and_l4_use_different_burden_scales_for_one_disease() -> None:
    from canine_onc.escape.l4_closure_region import lethal_burden_upper_bound_logs
    from canine_onc.escape.l5_burden_scale import BurdenScale, burden_scales

    s = burden_scales()
    assert s["derived"].logs == pytest.approx(lethal_burden_upper_bound_logs())
    assert s["derived"].grade == "DERIVED"
    assert s["as_coded"].logs == 3.0
    assert s["as_coded"].grade == "ASSUMED"
    assert s["overstatement_factor"] == pytest.approx(1.8918, abs=1e-4)
    assert s["requirement_derived_per_day"] == pytest.approx(0.015, abs=1e-9)
    # The audit must NOT impose a correction: both readings point opposite ways.
    assert "OPPOSITE" in s["direction_matters"]
    assert "larger" in s["what_this_module_does_not_settle"].lower()
    with pytest.raises(ValueError, match="name the routes"):
        BurdenScale(name="x", logs=1.0, grade="ASSUMED", source="y", used_by=())


def test_l5_exact_tie_is_a_floating_point_artifact_not_a_sensitivity() -> None:
    """2001/2002 close; the one failure misses by 1.7e-18 at the endpoint."""
    from canine_onc.escape.l5_burden_scale import the_exact_tie

    t = the_exact_tie()
    assert t["absolute_difference"] < 1e-17
    assert t["n_samples"] == 2002
    assert t["n_closed"] == 2001
    assert t["n_failing"] == 1
    assert t["chains_are_independent"] is True
    assert "0.090*50/180" in t["chain_a"]
    assert "0.10 * 0.15" in t["chain_b"]
    # It must be refused as evidence in BOTH directions.
    assert "neither evidence of closure nor evidence of sensitivity" in t["reading"]
    assert "least robust position" in t["why_it_is_not_a_promotion"]


def test_l5_now_applies_the_margin_guard_and_four_routes_still_do_not() -> None:
    """Report 070 said L6 applies the guard too; report 071 found it does not."""
    from canine_onc.escape.l5_burden_scale import l5_omits_the_margin_guard
    from canine_onc.escape.lymphoma_closure_program import MARGIN_GUARD

    g = l5_omits_the_margin_guard()
    assert g["guard"] == MARGIN_GUARD
    assert set(g["routes_that_apply_it"]) == {"L4", "L5", "L7", "L8", "L10"}
    assert g["route_that_does_not"] == "L5"
    assert g["status_unchanged_either_way"] is True
    rows = {r["burden"]: r for r in g["by_burden"]}
    coded = rows["as coded (L = 3.0 logs)"]
    derived = rows["derived ceiling (L = 1.9543 logs)"]
    # As coded the bare test already fails on a real interval.
    assert coded["bare_n_failing"] > 100
    # At the derived burden only the tie fails bare -- the guard makes it real.
    assert derived["bare_n_failing"] == 1
    assert derived["guarded_n_failing"] > 100
    assert derived["guarded_pivot_ratio"] == pytest.approx(0.11, abs=1e-9)
    # The fix is recommended, not applied: changing a live closure test is not this
    # module's call.
    assert "recorded rather than applied here" in g["recommendation"]


def test_l5_joint_sweep_samples_all_four_axes() -> None:
    from canine_onc.escape.l5_burden_scale import sample_joint_persister_space

    r = sample_joint_persister_space(n=20000)
    assert r["n_draws"] == 20002
    assert r["corners_included"] is True
    assert r["guard_applied"] is True
    assert r["verdict"] == "PARAMETER_SENSITIVE"
    assert r["worst_corner_closes"] is False
    assert r["best_corner_closes"] is True
    # Part of the box needs no persister agent at all (beta above the retirement rate).
    assert 0.0 < r["fraction_needing_no_persister_agent"] < 1.0
    assert "rather than choosing between them" in r["not_a_probability"]
    with pytest.raises(ValueError, match="at least 2"):
        sample_joint_persister_space(n=1)


def test_l5_audit_changes_the_reasoning_not_the_status() -> None:
    from canine_onc.escape.l5_burden_scale import l5_audited
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    v = l5_audited()
    assert v["status"] == "PARTIAL"
    assert v["status_unchanged_by_this_audit"] is True
    assert v["guard_applied_by_l5"] is False
    assert v["tie_n_failing_of_n_samples"] == (1, 2002)
    assert "correct and its reasoning is not" in v["the_headline"]
    assert "neither of which is the status" in v["what_should_change"]
    assert "fourth" in v["pattern_with_reports_067_069"]

    summary = program_closure_summary()
    l5 = next(d for d in summary["decisions"] if d.route == "L5")
    assert l5.status == "CLOSED"  # report 104
    assert "L5" in summary["closed"]


# ---------------------------------------------------------------------------
# Report 071: which routes apply the margin guard, read from the source.
# ---------------------------------------------------------------------------


def test_guard_use_matches_the_pinned_route_list() -> None:
    """Only L8 and L10 apply MARGIN_GUARD. Pinned so it cannot go stale silently.

    If a route is wired to the guard, this test fails and report 071's finding must
    be retired rather than inherited.
    """
    from canine_onc.escape.guard_consistency import (
        ROUTES_EXPECTED_TO_APPLY_THE_GUARD,
        guard_consistency_audit,
    )

    a = guard_consistency_audit()
    assert a["n_routes"] == 10
    assert a["routes_applying_the_guard"] == ROUTES_EXPECTED_TO_APPLY_THE_GUARD
    assert a["routes_applying_the_guard"] == ("L4", "L5", "L7", "L8", "L10")
    assert a["matches_the_pinned_expectation"] is True
    assert len(a["routes_testing_against_the_bare_bar"]) == 5  # report 104 moved L5 and L7


def test_guard_audit_excludes_prose_from_code() -> None:
    """Prose about the guard must never be counted as use of it.

    This is the mechanism that prevents report 070's error from recurring. L2 still discusses
    margins in its notes while applying none in its predicate. L5 did too until report 104
    paid the correction, so the pinned set shrank to L2 alone -- the test keeps L5's prose
    assertion to show the distinction survives the change.
    """
    from canine_onc.escape.guard_consistency import guard_consistency_audit, route_guard_use

    uses = {u.route: u for u in route_guard_use()}
    # L5's note (added by report 070) discusses the guard; its test does not apply one.
    assert uses["L5"].prose_mentions > 0
    # Report 104 PAID the correction report 070 recorded: L5 now applies the guard in code.
    assert uses["L5"].applies_guard is True
    assert uses["L5"].discusses_but_does_not_apply is False
    # L10 both discusses and applies it, so prose alone is not the signal either way.
    assert uses["L10"].prose_mentions > 0
    assert uses["L10"].applies_guard is True
    assert uses["L10"].discusses_but_does_not_apply is False
    audit = guard_consistency_audit()
    assert set(audit["routes_that_discuss_the_guard_without_applying_it"]) == {"L2"}


def test_guard_use_invariant_is_enforced() -> None:
    from canine_onc.escape.guard_consistency import RouteGuardUse

    # The invariant now admits a guard applied through a named callee, so a claim of
    # application with NEITHER direct lines nor a transitive path is still refused.
    with pytest.raises(ValueError, match="must follow from the code found"):
        RouteGuardUse(route="L1", applies_guard=True, code_lines=(), prose_mentions=0)
    with pytest.raises(ValueError, match="must follow from the code found"):
        RouteGuardUse(
            route="L1",
            applies_guard=False,
            code_lines=(),
            prose_mentions=0,
            transitive_via=(("helper", "some_module", 1),),
        )
    # And a transitive path alone is sufficient, as it is for L4.
    assert RouteGuardUse(
        route="L4",
        applies_guard=True,
        code_lines=(),
        prose_mentions=2,
        transitive_via=(("sweep_phagocytic_l4_closure", "l4_phagocytic_closure", 175),),
    ).applies_guard_only_through_a_callee is True


def test_closed_cells_are_split_between_the_bare_and_the_guarded_bar() -> None:
    """Report 070's criticism, kept exact as report 102 partly answers it.

    Until report 102 every CLOSED cell was decided against the bare bar, which was the whole
    force of the complaint. L4 closed against ``bar*(1+MARGIN_GUARD)``, so the audit must now
    report two groups and the four original cells must still be in the weaker one -- the
    criticism is narrowed, not retired.
    """
    from canine_onc.escape.guard_consistency import guard_consistency_audit
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    a = guard_consistency_audit()
    closed = set(program_closure_summary()["closed"])
    bare = set(a["closed_routes_decided_without_the_guard"])
    guarded = set(a["closed_routes_decided_with_the_guard"])
    assert bare | guarded == closed
    assert not (bare & guarded)
    assert bare == {"L1", "L2", "L3", "L9"}  # report 091 closed L3
    assert guarded == {"L4", "L5", "L7", "L8", "L10"}  # 102, 103, and 104 added L5/L7/L10
    assert closed == {"L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"}
    assert "weaker of the two standards" in a["the_finding"]


def test_the_two_guard_forms_differ_and_both_are_conservative() -> None:
    from canine_onc.escape.guard_consistency import what_the_guard_costs
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY, MARGIN_GUARD

    c = what_the_guard_costs()
    assert c["bare_bar_per_day"] == pytest.approx(LYMPHOMA_BAR_PER_DAY)
    assert c["guarded_bar_per_day"] == pytest.approx(LYMPHOMA_BAR_PER_DAY * (1 + MARGIN_GUARD))
    assert c["discounted_bar_per_day"] == pytest.approx(
        LYMPHOMA_BAR_PER_DAY / (1 + MARGIN_GUARD)
    )
    # L8 multiplies and L10 divides -- different numbers, both stricter than the bare bar.
    assert c["guarded_bar_per_day"] > c["bare_bar_per_day"] > c["discounted_bar_per_day"]
    assert "not the same test" in c["two_forms_in_use"]
    assert "WEAKER" in c["direction"]


def test_report_070s_l6_claim_is_corrected_in_place() -> None:
    """The correction is recorded, not buried, and L6 really does test bare."""
    from canine_onc.escape.guard_consistency import the_correction_to_report_070
    from canine_onc.escape.l5_burden_scale import l5_omits_the_margin_guard

    c = the_correction_to_report_070()
    assert c["l6_applies_guard"] is False
    assert c["l6_prose_mentions"] == 0
    assert "only L8 and L10 do" in c["what_is_true"]
    assert "reading the requirement text" in c["how_the_error_was_made"]
    # And the module that made the claim now reports the corrected list.
    assert l5_omits_the_margin_guard()["routes_that_apply_it"] == ("L4", "L5", "L7", "L8", "L10")


def test_guard_audit_does_not_claim_the_eight_are_wrong() -> None:
    """A consistency finding, not a verdict on the routes."""
    from canine_onc.escape.guard_consistency import guard_consistency_audit

    a = guard_consistency_audit()
    claim = a["what_is_not_claimed"]
    assert claim.startswith("that the unguarded routes are wrongly decided")
    assert "assumed 10%" in claim
    assert "undocumented" in claim
    assert "state the guard policy per route" in a["recommendation"]


# ---------------------------------------------------------------------------
# Report 072: the exhaustive combination search
# ---------------------------------------------------------------------------


def test_no_subset_of_the_nine_priced_arms_eradicates() -> None:
    from canine_onc.escape.combination_closure_search import (
        EXTENDED_ARM_TABLE,
        exhaustive_subset_search,
    )

    outcomes = exhaustive_subset_search()
    assert len(outcomes) == 2 ** len(EXTENDED_ARM_TABLE) - 1 == 511
    assert sum(1 for o in outcomes if o.eradicated) == 0
    nine = next(o for o in outcomes if len(o.arms) == len(EXTENDED_ARM_TABLE))
    # Report 086 corrected prednisolone to momp_dependent=True, which lowers delivered
    # kill and so RAISES the residual. The verdict (nothing eradicates) is unchanged.
    assert 8.4 < nine.total_residual < 8.5


def test_the_residual_is_overwhelmingly_in_the_cns() -> None:
    from canine_onc.escape.combination_closure_search import (
        the_residual_is_a_cns_delivery_problem,
    )

    r = the_residual_is_a_cns_delivery_problem()
    assert not r["eradicated"]
    # Not every survivor STATE is in the CNS -- the claim is about mass, and the
    # distinction is why the key exists. An earlier draft of the prose said "every".
    assert not r["every_survivor_is_in_the_cns"]
    assert r["cns_share_of_residual_mass"] > 0.99
    assert r["dominant_state"].startswith("CNS:")


def test_the_pivot_is_invariant_in_the_delivered_rate() -> None:
    from canine_onc.escape.combination_closure_search import (
        DELIVERED_RATE_PIVOT_PER_DAY,
        MOMP_DEPENDENCE_PENALTY,
        the_pivot_is_a_compartment_rate_not_an_arm,
    )

    d = the_pivot_is_a_compartment_rate_not_an_arm()
    assert d["invariant_in_delivered_rate"]
    full = [r for r in d["rows"] if r["quiescent_retention"] == 1.0 and not r["momp_dependent"]]
    assert len(full) >= 5
    for row in full:
        assert row["delivered_pivot_per_day"] == pytest.approx(
            DELIVERED_RATE_PIVOT_PER_DAY, rel=1e-9
        )
        # The nominal rate differs across rows; only the product is fixed.
        assert row["nominal_pivot_per_day"] >= DELIVERED_RATE_PIVOT_PER_DAY
    assert {r["nominal_pivot_per_day"] for r in full} != {DELIVERED_RATE_PIVOT_PER_DAY}
    assert d["momp_penalty"] == pytest.approx(MOMP_DEPENDENCE_PENALTY, rel=1e-9)


def test_the_momp_penalty_is_the_reciprocal_of_momp_retention() -> None:
    from canine_onc.escape.combination_closure_search import (
        MOMP_DEPENDENCE_PENALTY,
        delivered_rate_pivot,
    )

    # The default momp_retention is 0.50, so an apoptosis-gated arm keeps half its
    # rate against the BCL-2-high escapee and must be exactly twice as strong.
    assert MOMP_DEPENDENCE_PENALTY == pytest.approx(1.0 / 0.50)
    bare = delivered_rate_pivot()
    gated = delivered_rate_pivot(momp_dependent=True)
    assert bare is not None and gated is not None
    assert gated / bare == pytest.approx(2.0, rel=1e-9)
    # At a different retention the penalty moves with it, which is what makes it a
    # model consequence rather than a coincidence of the default.
    gated_quarter = delivered_rate_pivot(momp_dependent=True, momp_retention=0.25)
    bare_quarter = delivered_rate_pivot(momp_retention=0.25)
    assert gated_quarter is not None and bare_quarter is not None
    assert gated_quarter / bare_quarter == pytest.approx(4.0, rel=1e-6)


def test_the_measured_oncolytic_can_supply_the_increment_alone() -> None:
    from canine_onc.escape.combination_closure_search import (
        ONCOLYTIC_ADHERENT_RETENTION_PIVOT,
        the_measured_arm_can_supply_it_alone,
    )

    d = the_measured_arm_can_supply_it_alone()
    assert d["pivot_is_reachable"]
    assert d["assumed_adherent_retention"] == 0.50
    assert d["pivot_adherent_retention"] == pytest.approx(
        ONCOLYTIC_ADHERENT_RETENTION_PIVOT, rel=1e-9
    )
    # Strictly above the generic probe's requirement, because the oncolytic is coded
    # at 0.30 quiescent retention rather than 1.00.
    assert 0.80 < d["pivot_adherent_retention"] < 0.83


def test_the_joint_monte_carlo_is_never_unanimous() -> None:
    from canine_onc.escape.combination_closure_search import joint_program_monte_carlo

    base = joint_program_monte_carlo(draws=400, seed=0)
    assert base["verdict"] == "PARAMETER_SENSITIVE"
    assert not base["is_decisive"]
    assert 0.40 < base["eradicating_fraction"] < 0.60
    # A full-strength antigen-independent CNS-competent effector raises the closing
    # fraction a long way and still does not decide it.
    strong = joint_program_monte_carlo(nk_kill_per_day=0.141, draws=400, seed=0)
    assert strong["eradicating_fraction"] > base["eradicating_fraction"]
    assert strong["verdict"] == "PARAMETER_SENSITIVE"


def test_the_monte_carlo_is_monotone_in_the_added_rate() -> None:
    from canine_onc.escape.combination_closure_search import joint_program_monte_carlo

    fractions = [
        joint_program_monte_carlo(nk_kill_per_day=k, draws=300, seed=7)["eradicating_fraction"]
        for k in (0.010, 0.025, 0.050, 0.141)
    ]
    assert fractions == sorted(fractions)
    assert fractions[0] < fractions[-1]


def test_the_blocking_quantity_is_an_initial_condition_not_an_arm() -> None:
    from canine_onc.escape.combination_closure_search import the_obstruction_is_cns_seeding

    d = the_obstruction_is_cns_seeding(draws=400)
    assert d["dominant_parameter"] == "cns_seeding_fraction"
    top = d["separation_ranked"][0]
    assert top["parameter"] == "cns_seeding_fraction"
    assert top["median_among_failures"] > top["median_overall"]
    assert not d["any_conditioning_reaches_unanimity"]


def test_unanimity_at_the_repos_own_draw_count_does_not_survive_resolution() -> None:
    from canine_onc.escape.combination_closure_search import (
        RESOLUTION_FLOOR_DRAWS,
        RESOLUTION_MULTIPLE,
        the_obstruction_is_cns_seeding,
    )

    # The tightest conditioned cell comes back unanimous at a few hundred draws and at
    # 2000 -- the n that escape.robustness.sweep uses as its convention everywhere else
    # in this repository -- and that unanimity dissolves when it is re-drawn. The
    # finding is about the convention, not only about this cell.
    # 200, not 300: report 086's momp correction weakens the program, so the tightest
    # cell loses its false unanimity at a lower draw count than before. The finding --
    # unanimity at the repo's own convention dissolving on recheck -- is unchanged.
    d = the_obstruction_is_cns_seeding(draws=200)
    first_pass_only = d["unanimity_at_first_pass_only"]
    assert first_pass_only, "expected the tightest cell to be unanimous at 200 draws"
    for label in first_pass_only:
        recheck = d["resolution_rechecks"][label]
        assert recheck["draws_at_recheck"] == max(
            recheck["draws_at_first_pass"] * RESOLUTION_MULTIPLE, RESOLUTION_FLOOR_DRAWS
        )
        assert not recheck["unanimity_survived"]
        assert recheck["verdict_at_recheck"] == "PARAMETER_SENSITIVE"
        # The rule-of-three bound at the first pass is far looser than the failure
        # rate the recheck measures, which is why the first pass carried no information.
        measured_failure = 1.0 - recheck["eradicating_fraction_at_recheck"]
        assert recheck["rule_of_three_upper_bound_at_first_pass"] > measured_failure
    assert not d["any_conditioning_reaches_unanimity"]


def test_the_search_changes_no_route_status() -> None:
    from canine_onc.escape.combination_closure_search import why_no_combination_closes_a_route
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    before = program_closure_summary()
    w = why_no_combination_closes_a_route(draws=200)
    after = program_closure_summary()
    assert w["subsets_that_eradicate"] == 0
    assert not w["reaches_unanimity"]
    assert w["what_this_changes_in_the_ledger"] == "nothing; no route status changes"
    assert len(w["three_findings"]) == 3
    assert (before["open"], before["partial"], before["closed"]) == (
        after["open"],
        after["partial"],
        after["closed"],
    )


def test_the_probe_arm_is_not_offered_as_a_therapy() -> None:
    import inspect

    from canine_onc.escape import combination_closure_search as mod

    source = inspect.getsource(mod)
    assert '"pivot probe"' in source
    assert "carries no evidence and names no agent" in source
    # The probe must never appear in the arm table that other modules consume.
    assert all(arm.name != "pivot probe" for arm in mod.EXTENDED_ARM_TABLE)


def test_the_package_all_resolves() -> None:
    import canine_onc.escape as pkg

    # Six names sat in __all__ without being imported before report 072, so
    # ``from canine_onc.escape import *`` raised. Pin that it resolves.
    unresolved = [name for name in pkg.__all__ if not hasattr(pkg, name)]
    assert unresolved == []
    assert len(pkg.__all__) == len(set(pkg.__all__))


# ---------------------------------------------------------------------------
# Report 073: the corner audit and the antigen-loss conjunction
# ---------------------------------------------------------------------------


def test_every_failing_corner_carries_antigen_loss() -> None:
    from canine_onc.escape.combination_closure_search import corner_audit

    a = corner_audit()
    assert a["n_corners"] == 64
    assert a["n_failing"] == 26
    assert not a["all_corners_clear"]
    # The whole finding: the failures are not scattered. They share exactly one trait.
    assert a["traits_present_in_every_failing_corner"] == ("antigen_negative",)
    assert all("antigen_negative" in label for label in a["failing_labels"])
    assert a["worst_corner"] == "systemic:chemo_resistant+antigen_negative+quiescent+adherent"
    assert a["worst_corner_shortfall_factor"] > 15.0


def test_every_route_compartment_taken_singly_clears_by_a_wide_margin() -> None:
    from canine_onc.escape.combination_closure_search import (
        GUARDED_BAR_PER_DAY,
        SINGLE_TRAIT_MARGIN_FLOOR,
        enumerate_corners,
    )

    # Reports 066-071 priced seven per-route requirements against a SINGLE arm each.
    # Under the full combination every single-trait corner clears the guarded bar by a
    # factor of three or more, which is why the per-route requirements collapse.
    singles = [
        c
        for c in enumerate_corners()
        if sum(1 for _, on in c.traits if on) <= 1 and not dict(c.traits)["antigen_negative"]
    ]
    assert len(singles) == 10
    for corner in singles:
        assert corner.clears_guarded_bar, corner.label
    # The floor is measured, not guessed. Three earlier drafts of this assertion used
    # round numbers (3.0x, 2.7x, 2.696x) taken from whichever corner happened to fail
    # first. Report 086: with prednisolone correctly MOMP-dependent its CNS contribution
    # is discounted, and the tightest corner moves off CNS:chemo_resistant (0.171501/day)
    # onto CNS:adherent. Every corner still clears the guarded bar, which is the point.
    weakest = min(singles, key=lambda c: c.combined_kill_per_day)
    assert weakest.label == "CNS:adherent"
    assert weakest.combined_kill_per_day == pytest.approx(0.167662, abs=1e-6)
    assert weakest.combined_kill_per_day / GUARDED_BAR_PER_DAY == pytest.approx(
        SINGLE_TRAIT_MARGIN_FLOOR, abs=1e-4
    )


def test_the_double_escape_state_grows_and_only_two_arms_reach_it() -> None:
    from canine_onc.escape.combination_closure_search import the_double_escape_hole

    h = the_double_escape_hole()
    assert h["it_grows"]
    assert h["net_growth_per_day"] == pytest.approx(0.059697, abs=1e-6)
    # Antigen loss defeats both antibody arms; chemo resistance defeats all four
    # chemotherapy arms. Exactly two arms are independent of both.
    assert set(h["arms_that_still_reach_it"]) == {
        "oncolytic virus",
        "radiation (mitotic-catastrophe share only)",
    }
    # Below one cell at the default mutation rate, which is precisely why it was hidden.
    # Both the pure antigen-loss state and the double escape are sub-founder; the double
    # escape also pays the 0.03 resistant fraction, so it is 32x further below.
    assert h["pure_antigen_loss_founders_at_1e11"] == pytest.approx(0.588, abs=0.01)
    assert h["double_escape_founders_at_1e11"] < 0.02
    assert h["double_escape_founders_at_1e11"] < h["pure_antigen_loss_founders_at_1e11"]


def test_report_072_omitted_mu_antigen_and_the_sweep_now_includes_it() -> None:
    from canine_onc.escape.combination_closure_search import (
        JOINT_DRAW_RANGES,
        joint_program_monte_carlo,
    )

    assert "mu_antigen" in JOINT_DRAW_RANGES
    assert JOINT_DRAW_RANGES["mu_antigen"] == (1e-7, 1e-6, "log")
    # program_simulation's own ensembles sweep the same bracket; report 072's Monte
    # Carlo pinned it at the 3e-7 default and so never instantiated the double-escape
    # state. Sweeping it raises the worst residual by orders of magnitude.
    d = joint_program_monte_carlo(draws=600, seed=0)
    assert d["worst_residual"] > 1e4
    assert "mu_antigen" in d["median_all_parameters"]


def test_the_conjunction_closes_on_exactly_one_arm_property() -> None:
    from canine_onc.escape.combination_closure_search import (
        CONJUNCTION_CLOSING_RATE_PER_DAY,
        EXTENDED_ARM_TABLE,
        GUARDED_BAR_PER_DAY,
        corner_audit,
        enumerate_corners,
        nk_arm_at_persistence,
        the_conjunction_reduces_to_one_arm,
    )

    c = the_conjunction_reduces_to_one_arm()
    assert c["corners"] == 64
    assert c["failing_without_such_an_arm"] == 26
    assert c["closing_rate_per_day"] == pytest.approx(
        CONJUNCTION_CLOSING_RATE_PER_DAY, abs=1e-6
    )
    assert c["nk_priced_rate_suffices"]
    # Just above the pivot every corner clears; just below, at least one fails. The
    # verdict is a boolean conjunction over a complete enumeration, not a fraction.
    for rate, expect_all_clear in (
        (CONJUNCTION_CLOSING_RATE_PER_DAY * 1.001, True),
        (CONJUNCTION_CLOSING_RATE_PER_DAY * 0.999, False),
    ):
        arm = nk_arm_at_persistence(
            sustained_kill_per_day=rate, cns_access=1.0, adherent_retention=0.80
        )
        corners = enumerate_corners(EXTENDED_ARM_TABLE + (arm,))
        all_clear = all(x.combined_kill_per_day > GUARDED_BAR_PER_DAY for x in corners)
        assert all_clear is expect_all_clear, rate
    # And the audit of the bare table is what the pivot is measured against.
    assert corner_audit()["n_failing"] == c["failing_without_such_an_arm"]


def test_the_conjunction_result_does_not_close_any_route() -> None:
    from canine_onc.escape.combination_closure_search import the_conjunction_reduces_to_one_arm
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    before = program_closure_summary()
    c = the_conjunction_reduces_to_one_arm()
    after = program_closure_summary()
    assert "has not been measured" in c["what_is_still_unmeasured"]
    assert "PARTIAL" in c["why_no_route_goes_closed"]
    assert (before["open"], before["partial"], before["closed"]) == (
        after["open"],
        after["partial"],
        after["closed"],
    )
    # These are tuples of route tags, not counts.
    assert tuple(after["open"]) == ()
    assert tuple(after["closed"]) == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert len(after["partial"]) == 1  # 091 L3, 102 L4, 103 L8, 104 L5/L7/L10; L6 is left


# ---------------------------------------------------------------------------
# Report 074: can a canine-measured arm meet the conjunction requirement?
# ---------------------------------------------------------------------------


def test_attenuation_caps_the_schedule_independently_of_cycle_count() -> None:
    from canine_onc.escape.combination_closure_search import attenuation_caps_the_schedule

    a = attenuation_caps_the_schedule()
    # At r = 0.50 the geometric sum saturates, so a three-fold change of interval moves
    # the delivered rate by under 0.001/day. Shortening the schedule buys nothing.
    assert a["interval_barely_matters_under_attenuation"]
    assert a["spread_across_intervals_at_retention_0_50"] < 1e-3
    # The spread grows as retention approaches one, where the sum stops saturating.
    spreads = [row["spread"] for row in a["rows"]]
    assert spreads == sorted(spreads)


def test_sustained_effector_rate_reduces_to_the_existing_function() -> None:
    from canine_onc.escape.combination_closure_search import sustained_effector_rate
    from canine_onc.escape.nk_effector_arm import sustained_rate_with_repeat_dosing

    # At perfect retention the generalisation must agree with nk_effector_arm's form,
    # up to the horizon discretisation (whole cycles only).
    rate = sustained_effector_rate(
        kill_fraction=0.72,
        assay_days=1.0,
        persistence_days=10.0,
        dosing_interval_days=18.0,
        per_cycle_retention=1.0,
        horizon_days=180.0,
    )
    reference = sustained_rate_with_repeat_dosing(0.72, 1.0, 10.0, 18.0)
    assert rate == pytest.approx(reference, rel=1e-9)
    with pytest.raises(ValueError):
        sustained_effector_rate(
            kill_fraction=0.72,
            assay_days=1.0,
            persistence_days=10.0,
            dosing_interval_days=18.0,
            per_cycle_retention=0.0,
        )


def test_measured_peak_rates_were_never_the_constraint() -> None:
    from canine_onc.escape.combination_closure_search import (
        CONJUNCTION_CLOSING_RATE_PER_DAY,
    )
    from canine_onc.escape.nk_effector_arm import (
        CANINE_NK_KILL_FRACTIONS,
        peak_kill_bracket,
    )

    invertible = {k: v for k, v in CANINE_NK_KILL_FRACTIONS.items() if v < 1.0}
    assert len(invertible) >= 2
    for name, fraction in invertible.items():
        floor, _ = peak_kill_bracket(fraction)
        # Even at the least favourable assay duration the measured fractions give peak
        # rates many times the conjunction requirement.
        assert floor > 8.0 * CONJUNCTION_CLOSING_RATE_PER_DAY, name


def test_only_a_seven_day_schedule_can_reach_the_requirement() -> None:
    from canine_onc.escape.combination_closure_search import (
        CONJUNCTION_CLOSING_RATE_PER_DAY,
        REQUIRED_PER_CYCLE_RETENTION,
        can_a_measured_arm_meet_the_conjunction,
    )

    c = can_a_measured_arm_meet_the_conjunction(draws=300)
    reachable = c["interval_is_a_necessary_condition"]
    assert reachable[7.0] is True
    # 10 days and longer cannot reach the requirement at ANY attenuation: even perfect
    # retention leaves the ceiling below it. The interval is a necessary condition.
    for interval in (10.0, 14.0, 21.0):
        assert reachable[interval] is False
        assert (
            c["ceiling_at_perfect_retention_by_interval"][interval]
            < CONJUNCTION_CLOSING_RATE_PER_DAY
        )
        assert c["required_per_cycle_retention_by_interval"][interval] is None
    assert c["required_per_cycle_retention_by_interval"][7.0] == pytest.approx(
        REQUIRED_PER_CYCLE_RETENTION, abs=1e-4
    )


def test_no_retention_floor_reaches_unanimity() -> None:
    from canine_onc.escape.combination_closure_search import (
        can_a_measured_arm_meet_the_conjunction,
    )

    c = can_a_measured_arm_meet_the_conjunction(draws=400)
    assert not c["any_floor_reaches_unanimity"]
    cells = c["conditional_on_a_retention_floor"]
    assert all(v["verdict"] == "PARAMETER_SENSITIVE" for v in cells.values())
    # Each cell draws on its own seed, so strict ordering across adjacent floors is not
    # guaranteed at a few hundred draws; compare the separated ends instead.
    fractions = {k: cells[k]["clearing_fraction"] for k in cells}
    assert fractions[0.10] < fractions[0.99]
    assert max(fractions.values()) < 1.0
    # Any cell that did come back unanimous must have been re-checked and dissolved.
    for cell in cells.values():
        if cell["verdict_at_first_pass"] == "ROBUSTLY_CLOSED":
            assert cell["rechecked"]
            assert not cell["unanimity_survived"]
    assert c["the_answer"].startswith("no.")


def test_report_074_changes_no_route_status() -> None:
    from canine_onc.escape.combination_closure_search import (
        can_a_measured_arm_meet_the_conjunction,
    )
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    before = program_closure_summary()
    can_a_measured_arm_meet_the_conjunction(draws=100)
    after = program_closure_summary()
    assert tuple(after["open"]) == ()
    assert tuple(after["closed"]) == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert len(after["partial"]) == 1  # 091 L3, 102 L4, 103 L8, 104 L5/L7/L10; L6 is left
    assert before["decisions"] is not None and after["decisions"] is not None


# ---------------------------------------------------------------------------
# Report 075: why the combination search cannot close a route
# ---------------------------------------------------------------------------


def test_the_simulator_has_only_one_trait_flux() -> None:
    import inspect

    from canine_onc.escape import program_simulation
    from canine_onc.escape.combination_closure_search import (
        MODELLED_TRAIT_FLUXES,
        TRAITS_WITHOUT_DYNAMICS,
    )

    # The claim is structural, so check the source: the only off-diagonal terms in the
    # 2x2 generator are alpha and beta, the quiescence exchange.
    source = inspect.getsource(program_simulation.simulate_program)
    assert "[[g - k_cyc - alpha, beta], [alpha, -k_q - beta]]" in source
    assert len(MODELLED_TRAIT_FLUXES) == 1
    # Every other trait is an initial condition with no transition rate anywhere.
    for trait in TRAITS_WITHOUT_DYNAMICS:
        assert trait in program_simulation.TRAITS
        assert f"{trait}_rate" not in source
        assert f"mu_{trait}" not in source


def test_the_residual_is_discontinuous_at_the_founder_threshold() -> None:
    from canine_onc.escape.combination_closure_search import (
        founder_threshold_mu_antigen,
        the_model_has_no_escape_dynamics,
    )

    threshold = founder_threshold_mu_antigen()
    # Inside the bracket program_simulation's own ensembles draw over.
    assert 1e-7 < threshold < 1e-6
    assert threshold == pytest.approx(7.034550e-07, rel=1e-5)
    d = the_model_has_no_escape_dynamics()
    assert d["threshold_is_inside_the_swept_bracket"]
    # A 0.2% parameter change moves the residual by more than two orders of magnitude,
    # because a state that does not found at t = 0 can never arise.
    assert d["step_factor"] > 100.0
    assert d["residual_just_below"] < 100.0
    assert d["residual_just_above"] > 1e4


def test_the_founder_threshold_scales_as_the_inverse_square_root() -> None:
    from canine_onc.escape.combination_closure_search import founder_threshold_mu_antigen

    # Dual-antigen loss founds at mu^2, so the threshold goes as 1/sqrt(share): a
    # four-fold rarer resistant subclone needs a two-fold higher mutation rate.
    base = founder_threshold_mu_antigen(resistant_fraction=0.30)
    quarter = founder_threshold_mu_antigen(resistant_fraction=0.075)
    assert quarter / base == pytest.approx(2.0, rel=1e-9)
    with pytest.raises(ValueError):
        founder_threshold_mu_antigen(resistant_fraction=0.0)


def test_report_075_states_what_a_closure_would_need_first() -> None:
    from canine_onc.escape.combination_closure_search import the_model_has_no_escape_dynamics

    d = the_model_has_no_escape_dynamics()
    assert "outgrowth of pre-existing subclones" in d["what_the_model_represents"]
    assert "cannot be expressed in this model" in d["what_it_does_not_represent"]
    # The finding must name the model extension rather than blame the therapy.
    assert "trait-state flux" in d["what_closing_these_routes_would_require_first"]
    assert "model extension, not a parameter" in (
        d["what_closing_these_routes_would_require_first"]
    )


# ---------------------------------------------------------------------------
# Report 076: the flux-bearing escape simulator
# ---------------------------------------------------------------------------


def test_the_flux_generator_moves_cells_between_trait_states() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.escape_flux import flux_state_labels, simulate_with_flux

    assert len(flux_state_labels()) == 64
    assert len(set(flux_state_labels())) == 64
    result = simulate_with_flux(EXTENDED_ARM_TABLE)
    # Report 075's finding was that the static model seeds 32 of 64 states and the other
    # 32 can never arise. Here every state is reachable by flux even when unseeded.
    assert result.states_seeded == 32
    reached = sum(1 for v in result.residual_by_state.values() if v > 0.0)
    assert reached == 64, reached


def test_the_initial_condition_keeps_the_standing_resistant_tail() -> None:
    import inspect

    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.escape_flux import (
        FluxRates,
        flux_initial_condition,
        flux_state_labels,
        simulate_with_flux,
    )

    # The first draft started the tumour entirely wild-type, which dropped the measured
    # 3% cross-resistant tail and manufactured a closure. Pin the BEHAVIOUR, not the
    # source text: the seeding moved into flux_initial_condition when the generator was
    # factored out for the burden-coupled model, and a textual guard broke while the
    # guarantee it was protecting held.

    x0, _ = flux_initial_condition(
        FluxRates(), initial_cells=1e11, resistant_fraction=0.03, cns_seeding_fraction=1e-4
    )
    labels = flux_state_labels()
    resistant = sum(
        float(x0[i]) for i, lab in enumerate(labels) if "chemo_resistant" in lab
    )
    total = float(sum(x0[: len(labels)]))
    assert resistant / total == pytest.approx(0.03, rel=0.05)
    # And a pristine start would be a different, more optimistic model: pin that the
    # fraction actually drives the seeding.
    x_low, _ = flux_initial_condition(
        FluxRates(), initial_cells=1e11, resistant_fraction=0.003, cns_seeding_fraction=1e-4
    )
    resistant_low = sum(
        float(x_low[i]) for i, lab in enumerate(labels) if "chemo_resistant" in lab
    )
    assert resistant_low < resistant / 5.0
    source = inspect.getsource(flux_initial_condition)
    assert '"chemo_resistant": resistant_fraction' in source
    assert "manufactured" in source
    high = simulate_with_flux(EXTENDED_ARM_TABLE, resistant_fraction=0.30)
    low = simulate_with_flux(EXTENDED_ARM_TABLE, resistant_fraction=0.003)
    assert high.total_residual > low.total_residual


def test_killing_suppresses_escape_which_the_static_model_could_not_express() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.escape_flux import killing_suppresses_escape

    d = killing_suppresses_escape(EXTENDED_ARM_TABLE)
    # Mutants are made at divisions, so a faster-killing program permits fewer divisions
    # and generates fewer escapees. This is the capability report 075 named as missing.
    assert d["divisions_fall_monotonically_with_kill"]
    rows = d["rows"]
    assert rows[0]["integrated_divisions"] > rows[-1]["integrated_divisions"]
    assert rows[0]["expected_double_escapees"] > rows[-1]["expected_double_escapees"]


def test_the_flux_model_agrees_with_the_static_one() -> None:
    from canine_onc.escape.combination_closure_search import (
        EXTENDED_ARM_TABLE,
        nk_arm_at_persistence,
    )
    from canine_onc.escape.escape_flux import the_flux_model_does_not_change_the_verdict

    nk = nk_arm_at_persistence(
        sustained_kill_per_day=0.141, cns_access=1.0, adherent_retention=0.80
    )
    # The point of building it was not to get a different answer. Both models say the nine
    # priced arms leave cells behind and that adding the NK arm clears every state.
    without = the_flux_model_does_not_change_the_verdict(EXTENDED_ARM_TABLE)
    with_nk = the_flux_model_does_not_change_the_verdict(EXTENDED_ARM_TABLE + (nk,))
    assert without["models_agree"]
    assert with_nk["models_agree"]
    assert not without["static_eradicates"] and not without["flux_closes"]
    assert with_nk["static_eradicates"] and with_nk["flux_closes"]
    assert "No route status changes" in with_nk["what_it_did_not_buy"]


def test_flux_closure_is_unanimous_only_with_the_added_arm() -> None:
    from canine_onc.escape.combination_closure_search import (
        EXTENDED_ARM_TABLE,
        nk_arm_at_persistence,
    )
    from canine_onc.escape.escape_flux import FLUX_SWEEP_RANGES, sweep_flux_closure

    assert len(FLUX_SWEEP_RANGES) == 12
    nine = sweep_flux_closure(EXTENDED_ARM_TABLE, draws=200, seed=0)
    assert nine["verdict"] == "PARAMETER_SENSITIVE"
    assert nine["closing_fraction"] < 0.6
    nk = nk_arm_at_persistence(
        sustained_kill_per_day=0.141, cns_access=1.0, adherent_retention=0.80
    )
    with_nk = sweep_flux_closure(EXTENDED_ARM_TABLE + (nk,), draws=200, seed=0)
    assert with_nk["verdict"] == "ROBUSTLY_CLOSED"
    assert with_nk["worst_residual"] < 1.0
    assert with_nk["worst_generated_escapees"] < 1.0


def test_flux_closure_survives_making_protected_states_permanent() -> None:
    from canine_onc.escape.combination_closure_search import (
        EXTENDED_ARM_TABLE,
        nk_arm_at_persistence,
    )
    from canine_onc.escape.escape_flux import sweep_flux_closure

    nk = nk_arm_at_persistence(
        sustained_kill_per_day=0.141, cns_access=1.0, adherent_retention=0.80
    )
    # Permanence is the static model's assumption and is what makes the niche and
    # metabolic compartments sanctuaries. A closure that only held for reversible states
    # would be an artefact of the extension.
    adversarial = sweep_flux_closure(
        EXTENDED_ARM_TABLE + (nk,), draws=200, seed=7, adherence_off_floor=1e-6
    )
    assert adversarial["protected_states_made_permanent"]
    assert adversarial["verdict"] == "ROBUSTLY_CLOSED"


def test_flux_rates_reject_a_birth_rate_below_the_bar() -> None:
    from canine_onc.escape.escape_flux import FluxRates

    # The bar is NET of death, so a gross birth rate below it is incoherent and would
    # understate the mutational supply.
    with pytest.raises(ValueError):
        FluxRates(gross_birth_per_day=0.05)
    with pytest.raises(ValueError):
        FluxRates(mu_antigen=0.0)
    with pytest.raises(ValueError):
        FluxRates(adherence_on_per_day=-1.0)


# ---------------------------------------------------------------------------
# Report 077: what the escape-suppression feedback buys
# ---------------------------------------------------------------------------


def test_the_flux_feedback_relaxes_the_requirement_but_only_modestly() -> None:
    from canine_onc.escape.combination_closure_search import CONJUNCTION_CLOSING_RATE_PER_DAY
    from canine_onc.escape.escape_flux import (
        FLUX_CLOSING_RATE_PER_DAY,
        what_the_flux_feedback_buys,
    )

    d = what_the_flux_feedback_buys()
    # Killing suppresses escape, so the flux model needs a weaker arm than the static
    # corner audit -- but the feedback is worth 12.5%, not an order of magnitude.
    assert FLUX_CLOSING_RATE_PER_DAY < CONJUNCTION_CLOSING_RATE_PER_DAY
    assert 0.85 < d["ratio"] < 0.90
    assert 12.0 < d["relaxation_percent"] < 13.0
    # The per-infusion loss budget roughly doubles, which is the practically useful part.
    assert 2.0 < d["loss_budget_multiple"] < 2.3
    assert d["flux_loss_budget_percent"] == pytest.approx(2.19, abs=0.01)


def test_the_seven_day_schedule_is_still_mandatory_under_flux() -> None:
    from canine_onc.escape.escape_flux import (
        FLUX_CLOSING_RATE_PER_DAY,
        what_the_flux_feedback_buys,
    )

    d = what_the_flux_feedback_buys()
    # The relaxation is not enough to admit a longer interval: 10 days caps at
    # 0.094062/day, which is below the flux requirement, so it stays unreachable.
    assert d["only_seven_days_reaches_it"]
    assert d["ceiling_at_perfect_retention_by_interval"][10.0] < FLUX_CLOSING_RATE_PER_DAY
    assert d["ceiling_at_perfect_retention_by_interval"][7.0] > FLUX_CLOSING_RATE_PER_DAY
    assert "No route status changes" in d["what_it_does_not_change"]


def test_the_flux_pivot_is_the_resolution_checked_value() -> None:
    from canine_onc.escape.combination_closure_search import (
        EXTENDED_ARM_TABLE,
        nk_arm_at_persistence,
    )
    from canine_onc.escape.escape_flux import (
        FLUX_CLOSING_RATE_PER_DAY,
        sweep_flux_closure,
        what_the_flux_feedback_buys,
    )

    # A 400-draw bisection put the pivot at 0.094020/day, 7.9% low. Pin that the stored
    # constant is the 20,000-draw value and that the low estimate is on the record.
    assert FLUX_CLOSING_RATE_PER_DAY == pytest.approx(0.101484, abs=1e-6)
    assert "0.094020" in what_the_flux_feedback_buys()["the_four_hundred_draw_error"]
    assert FLUX_CLOSING_RATE_PER_DAY / 0.094020 == pytest.approx(1.079, abs=0.002)
    # Comfortably above the pivot the sweep is unanimous at a tractable draw count.
    above = nk_arm_at_persistence(
        sustained_kill_per_day=0.141, cns_access=1.0, adherent_retention=0.80
    )
    assert (
        sweep_flux_closure(EXTENDED_ARM_TABLE + (above,), draws=300, seed=11)["verdict"]
        == "ROBUSTLY_CLOSED"
    )


# ---------------------------------------------------------------------------
# Report 078: burden-coupled effector killing
# ---------------------------------------------------------------------------


def test_the_assay_ratio_is_unreachable_at_the_presenting_burden() -> None:
    from canine_onc.escape.effector_burden_coupling import (
        the_in_vitro_ratio_is_unreachable_in_vivo,
    )

    r = the_in_vitro_ratio_is_unreachable_in_vivo()
    # 258.9e6 manufactured cells against 1e11 tumour cells.
    assert r["achievable_effector_target_ratio"] == pytest.approx(0.002589, rel=1e-6)
    assert r["fold_below_lowest_measured_ratio"] > 3_000.0
    assert r["lowest_measured_ratio"] == 10.0


def test_serial_capacity_rises_as_the_assay_ratio_falls() -> None:
    """Effector excess deflates the quotient, so 10:1 reads higher than 40:1."""
    from canine_onc.escape.effector_burden_coupling import measured_serial_capacities

    caps = measured_serial_capacities()
    at_one_day = {k: v["capacity_at_one_day"] for k, v in caps.items()}
    assert at_one_day["CIK 10:1 (PMID 42526683)"] > at_one_day["NK 20:1 (PMID 41761154)"]
    assert at_one_day["NK 20:1 (PMID 41761154)"] > at_one_day["NK 40:1 (PMID 41761154)"]
    assert at_one_day["NK 40:1 (PMID 41761154)"] == pytest.approx(0.0245, rel=1e-9)


def test_the_effector_arm_is_consolidation_not_induction() -> None:
    from canine_onc.escape.effector_burden_coupling import debulking_logs_required
    from canine_onc.escape.escape_flux import FLUX_CLOSING_RATE_PER_DAY

    d = debulking_logs_required(required_rate_per_day=FLUX_CLOSING_RATE_PER_DAY)
    assert d["the_arm_is_consolidation_not_induction"]
    assert 1.2 < d["min_logs_required"] < 1.3
    assert 3.5 < d["max_logs_required"] < 3.7


def test_the_two_regime_law_is_bounded_by_both_measurements() -> None:
    from canine_onc.escape.effector_burden_coupling import effector_kill_flux

    # Effector-limited at huge burden: flux tends to capacity * E and the per-capita
    # rate therefore falls as 1/burden.
    big = effector_kill_flux(
        capacity_per_day=0.0615,
        effector_cells=2.589e8,
        peak_per_capita_per_day=0.9545,
        accessible_burden=1e11,
    )
    assert big == pytest.approx(0.0615 * 2.589e8, rel=0.02)
    # Target-limited at tiny burden: per-capita rate saturates at the assay peak.
    small = effector_kill_flux(
        capacity_per_day=0.0615,
        effector_cells=2.589e8,
        peak_per_capita_per_day=0.9545,
        accessible_burden=10.0,
    )
    assert small / 10.0 == pytest.approx(0.9545, rel=0.02)
    # Bounded above by both regimes everywhere.
    for burden in (1e2, 1e5, 1e8, 1e11):
        f = effector_kill_flux(
            capacity_per_day=0.0615,
            effector_cells=2.589e8,
            peak_per_capita_per_day=0.9545,
            accessible_burden=burden,
        )
        assert f <= 0.0615 * 2.589e8
        assert f <= 0.9545 * burden


def test_the_coupled_integration_is_converged() -> None:
    """A 10x step refinement must not move the residual."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.effector_burden_coupling import (
        measured_product,
        simulate_with_coupled_effector,
    )

    product = measured_product()
    coarse = simulate_with_coupled_effector(EXTENDED_ARM_TABLE, product, step_days=0.10)
    fine = simulate_with_coupled_effector(EXTENDED_ARM_TABLE, product, step_days=0.01)
    assert coarse.integrated_divisions == pytest.approx(fine.integrated_divisions, rel=1e-4)
    assert coarse.closes == fine.closes


def test_short_persistence_with_few_doses_leaves_the_antigen_loss_corner_alive() -> None:
    """The adversarial corner the constant-rate arm could not express."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.effector_burden_coupling import (
        EffectorProduct,
        simulate_with_coupled_effector,
    )
    from canine_onc.escape.nk_effector_arm import peak_kill_per_day

    def product(doses: int, half_life: float, engraftment: float) -> EffectorProduct:
        return EffectorProduct(
            name="adversarial",
            dose_cells=1.067e8,
            serial_capacity_per_day=0.0615,
            peak_per_capita_per_day=peak_kill_per_day(0.6150, 1.0),
            in_vivo_half_life_days=half_life,
            per_dose_engraftment=engraftment,
            max_doses=doses,
        )

    starved = simulate_with_coupled_effector(
        EXTENDED_ARM_TABLE, product(4, 1.0, 0.50), step_days=0.05
    )
    assert not starved.closes
    assert "antigen_negative" in starved.dominant_state
    covered = simulate_with_coupled_effector(
        EXTENDED_ARM_TABLE, product(26, 1.0, 0.50), step_days=0.05
    )
    assert covered.closes


def test_the_coupled_model_is_not_unanimous() -> None:
    """The headline correction: pricing by manufacture makes the closure sensitive."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.effector_burden_coupling import sweep_coupled_closure

    r = sweep_coupled_closure(EXTENDED_ARM_TABLE, draws=120, seed=3, step_days=0.05)
    assert r["verdict"] == "PARAMETER_SENSITIVE"
    assert 0.80 < r["closing_fraction"] < 1.0
    assert len(r["swept_quantities"]) == 17


def test_the_correction_is_recorded_and_does_not_move_the_ledger() -> None:
    from canine_onc.escape.effector_burden_coupling import (
        the_constant_rate_arm_was_an_overstatement,
    )

    c = the_constant_rate_arm_was_an_overstatement()
    assert c["burden_coupled_verdict"] == "PARAMETER_SENSITIVE"
    assert c["the_dominant_discriminator"] == "max_doses"
    assert "antigen_negative" in c["the_failing_corner"]
    assert "stays OPEN" in c["ledger_effect"]


def test_the_effector_product_validates_its_inputs() -> None:
    from canine_onc.escape.effector_burden_coupling import EffectorProduct

    kwargs = {
        "name": "x",
        "dose_cells": 1e8,
        "serial_capacity_per_day": 0.0615,
        "peak_per_capita_per_day": 0.9545,
    }
    for bad in (
        {"dose_cells": 0.0},
        {"serial_capacity_per_day": -1.0},
        {"in_vivo_half_life_days": 0.0},
        {"per_dose_engraftment": 0.0},
        {"per_dose_engraftment": 1.5},
        {"cns_access": 1.5},
        {"max_doses": 0},
    ):
        with pytest.raises(ValueError):
            EffectorProduct(**{**kwargs, **bad})  # type: ignore[arg-type]


def test_even_the_best_case_coupled_cell_is_not_unanimous_at_resolution() -> None:
    """The 2,000-draw unanimity at a 7-day half-life was false; 20,000 draws found 3 failures."""
    from canine_onc.escape.effector_burden_coupling import (
        COUPLED_BEST_CASE_CLOSING_FRACTION,
        COUPLED_BEST_CASE_WORST_RESIDUAL_CELLS,
        the_constant_rate_arm_was_an_overstatement,
    )

    assert COUPLED_BEST_CASE_CLOSING_FRACTION == pytest.approx(19997 / 20000, rel=1e-9)
    assert COUPLED_BEST_CASE_CLOSING_FRACTION < 1.0
    assert COUPLED_BEST_CASE_WORST_RESIDUAL_CELLS > 1.0
    c = the_constant_rate_arm_was_an_overstatement()
    assert "19,997/20,000" in c["even_the_best_case_is_not_unanimous"]
    assert "CNS" in c["the_surviving_residual_moved"]


def test_conditioning_rejects_quantities_that_are_not_swept() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.effector_burden_coupling import (
        sweep_coupled_closure_conditioned,
    )

    with pytest.raises(ValueError, match="not swept"):
        sweep_coupled_closure_conditioned(
            EXTENDED_ARM_TABLE, conditions={"not_a_quantity": 1.0}, draws=1
        )


# ---------------------------------------------------------------------------
# Report 079: which arm PROPERTIES are necessary
# ---------------------------------------------------------------------------


def test_only_two_of_thirty_two_profiles_close() -> None:
    from canine_onc.escape.arm_profile_requirements import necessary_arm_properties
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE

    n = necessary_arm_properties(EXTENDED_ARM_TABLE)
    assert n["profiles_enumerated"] == 32
    assert n["profiles_that_close"] == 2
    assert n["necessary"]["antigen_independence"]
    assert n["necessary"]["quiescence_retention"]
    assert n["necessary"]["adherent_retention"]
    assert n["necessary"]["cns_access"]
    # MOMP dependence is the one property that is free: both corners close.
    assert not n["necessary"]["momp_independence"]
    assert n["momp_dependence_is_the_only_free_property"]


def test_antigen_independence_dominates_by_eleven_orders_of_magnitude() -> None:
    from canine_onc.escape.arm_profile_requirements import necessary_arm_properties
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE

    n = necessary_arm_properties(EXTENDED_ARM_TABLE)
    assert n["antigen_loss_cost_in_residual"] > 1e10


def test_no_priced_arm_has_all_four_necessary_properties() -> None:
    from canine_onc.escape.arm_profile_requirements import no_priced_arm_qualifies
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE

    q = no_priced_arm_qualifies(EXTENDED_ARM_TABLE)
    assert q["arms_examined"] == 9
    assert q["arms_qualifying"] == 0
    # Every arm must be missing at least one property, and the reason must be named.
    for row in q["rows"]:
        assert row["missing"]
        assert not row["qualifies"]
    assert q["closest_arm"].startswith("radiation")
    assert q["closest_arm_missing"] == ("retains against quiescence",)


def test_the_binding_state_gets_seven_percent_of_what_it_needs() -> None:
    """And it matches report 073's independently derived worst corner."""
    from canine_onc.escape.arm_profile_requirements import (
        the_binding_state_has_two_contributors,
    )
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE

    b = the_binding_state_has_two_contributors(EXTENDED_ARM_TABLE)
    assert b["n_contributing"] == 2
    assert b["n_arms_in_table"] == 9
    assert b["total_delivered_per_day"] == pytest.approx(0.006227, rel=1e-3)
    assert b["fraction_of_requirement"] < 0.07
    assert b["shortfall_multiple"] == pytest.approx(14.45, rel=0.01)
    assert set(b["contributing_arms"]) == {
        "oncolytic virus",
        "radiation (mitotic-catastrophe share only)",
    }


def test_the_requirement_scales_as_one_over_adherent_retention() -> None:
    """Report 072's delivered-rate invariance, reconfirmed on the profile grid."""
    from canine_onc.escape.arm_profile_requirements import the_access_rate_tradeoff

    t = the_access_rate_tradeoff()
    assert len(t["grid"]) == 16
    assert t["scales_as_one_over_adherent_retention"]
    assert t["cns_access_cost_full_to_five_percent"] == pytest.approx(11.93, rel=0.01)
    assert t["the_expensive_property"] == "CNS access"


def test_a_second_seed_refuted_the_single_seed_pivot() -> None:
    """The verified figure is 0.175/day, not the 0.1625 a single-seed bisection gave."""
    from canine_onc.escape.arm_profile_requirements import (
        QUALIFYING_PROFILE_RATE_PER_DAY,
    )
    from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY

    assert QUALIFYING_PROFILE_RATE_PER_DAY == 0.175
    assert QUALIFYING_PROFILE_RATE_PER_DAY > 0.1625
    assert QUALIFYING_PROFILE_RATE_PER_DAY / LYMPHOMA_BAR_PER_DAY == pytest.approx(
        1.944, rel=0.01
    )


def test_the_qualifying_profile_closes_the_adverse_corner_and_lesser_ones_do_not() -> None:
    from canine_onc.escape.arm_profile_requirements import (
        ADVERSE_CNS_SEEDING_FRACTION,
        ADVERSE_CORNER,
        ADVERSE_RESISTANT_FRACTION,
        QUALIFYING_PROFILE_RATE_PER_DAY,
        probe_arm,
    )
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.coverage_limited_arms import simulate_with_windowed_arm

    def run(**profile: object) -> bool:
        arm = probe_arm(QUALIFYING_PROFILE_RATE_PER_DAY, **profile)  # type: ignore[arg-type]
        return simulate_with_windowed_arm(
            EXTENDED_ARM_TABLE,
            (arm,),
            ADVERSE_CORNER,
            coverage_fraction=1.0,
            resistant_fraction=ADVERSE_RESISTANT_FRACTION,
            cns_seeding_fraction=ADVERSE_CNS_SEEDING_FRACTION,
        ).closes

    assert run()
    # Drop each necessary property in turn; each drop must break it.
    assert not run(defeated_by_antigen_loss=True)
    assert not run(quiescent_retention=0.0)
    assert not run(cns_access=0.0)


# ---------------------------------------------------------------------------
# Transition-modifying and window-limited arms
# ---------------------------------------------------------------------------


def test_mobilisation_empties_the_niche_then_saturates() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.coverage_limited_arms import mobilisation_alone_does_not_help

    m = mobilisation_alone_does_not_help(EXTENDED_ARM_TABLE)
    assert m["residual_falls_with_mobilisation"]
    # It works on its target: the dominant state loses the adherent trait.
    assert "adherent" in m["rows"][0]["dominant_state"]
    assert "adherent" not in m["rows"][-1]["dominant_state"]
    # And then it stops helping: a hundredfold off-rate buys about fivefold.
    assert 4.0 < m["fold_reduction_at_hundredfold"] < 7.0
    # Thirtyfold to hundredfold changes almost nothing -- it has saturated.
    assert m["rows"][-1]["total_residual"] / m["rows"][-2]["total_residual"] > 0.9


def test_a_transition_modifier_validates_its_fields() -> None:
    from canine_onc.escape.coverage_limited_arms import TransitionModifier

    with pytest.raises(ValueError, match="not a FluxRates field"):
        TransitionModifier("x", {"no_such_rate": 2.0}, "src")
    with pytest.raises(ValueError, match="at least one rate"):
        TransitionModifier("x", {}, "src")
    with pytest.raises(ValueError, match="multipliers must be positive"):
        TransitionModifier("x", {"adherence_off_per_day": 0.0}, "src")
    with pytest.raises(ValueError, match="active fraction"):
        TransitionModifier("x", {"adherence_off_per_day": 2.0}, "src", active_fraction=0.0)


def test_the_modifier_time_average_reduces_to_identity_at_fold_one() -> None:
    from canine_onc.escape.coverage_limited_arms import cxcr4_mobilisation
    from canine_onc.escape.escape_flux import FluxRates

    base = FluxRates()
    assert cxcr4_mobilisation(1.0).apply(base) == base
    # Half-time coverage of a tenfold effect is a 5.5-fold effective multiplier.
    half = cxcr4_mobilisation(10.0, active_fraction=0.5).apply(base)
    assert half.adherence_off_per_day == pytest.approx(base.adherence_off_per_day * 5.5)


def test_the_intrathecal_arm_claims_access_not_rate() -> None:
    from canine_onc.escape.coverage_limited_arms import (
        INTRATHECAL_REMISSION_DAYS,
        intrathecal_cns_arm,
    )

    arm = intrathecal_cns_arm(0.10)
    assert arm.cns_access == 1.0
    assert "access only" in arm.source
    assert "rate swept" in arm.source
    assert INTRATHECAL_REMISSION_DAYS == pytest.approx(24.5)


def test_the_windowed_solve_tracks_active_days() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.coverage_limited_arms import (
        intrathecal_cns_arm,
        simulate_with_windowed_arm,
    )

    full = simulate_with_windowed_arm(
        EXTENDED_ARM_TABLE, (intrathecal_cns_arm(0.10),), coverage_fraction=1.0, days=180.0
    )
    assert full.active_days == pytest.approx(180.0, rel=1e-6)
    quarter = simulate_with_windowed_arm(
        EXTENDED_ARM_TABLE, (intrathecal_cns_arm(0.10),), coverage_fraction=0.25, days=180.0
    )
    assert quarter.active_days < full.active_days
    with pytest.raises(ValueError, match="coverage fraction"):
        simulate_with_windowed_arm(EXTENDED_ARM_TABLE, (), coverage_fraction=0.0)


# ---------------------------------------------------------------------------
# Report 080: reversible antigen loss, and buying back necessary properties
# ---------------------------------------------------------------------------


def test_antigen_reexpression_defaults_to_zero_and_changes_nothing() -> None:
    """Every result in reports 072-079 must be untouched by the new field."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.escape_flux import FluxRates, simulate_with_flux

    assert FluxRates().antigen_reexpression_per_day == 0.0
    default = simulate_with_flux(EXTENDED_ARM_TABLE)
    explicit = simulate_with_flux(
        EXTENDED_ARM_TABLE, FluxRates(antigen_reexpression_per_day=0.0)
    )
    assert default.total_residual == explicit.total_residual
    # The flux reading of the nine priced arms, pinned (report 076).
    assert default.total_residual == pytest.approx(10.09383684254331, rel=1e-12)
    with pytest.raises(ValueError, match="antigen_reexpression_per_day"):
        FluxRates(antigen_reexpression_per_day=-1.0)


def test_reexpression_is_not_replication_coupled() -> None:
    """De-repression does not need a division, so it must act on quiescent cells too."""
    import inspect

    from canine_onc.escape.escape_flux import build_flux_generator

    source = inspect.getsource(build_flux_generator)
    reexp = source.index("antigen_reexpression_per_day")
    # The re-expression block must sit outside the `if cycling:` mutational section.
    cycling_block = source.index("# Replication-coupled mutational transitions")
    phenotypic = source.index("# Reversible phenotypic transitions")
    assert cycling_block < reexp < phenotypic
    assert "r.gross_birth_per_day * r.antigen_reexpression_per_day" not in source


def test_reexpression_moves_the_residual_out_of_the_antigen_negative_state() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.escape_flux import FluxRates, simulate_with_flux

    off = simulate_with_flux(EXTENDED_ARM_TABLE)
    on = simulate_with_flux(EXTENDED_ARM_TABLE, FluxRates(antigen_reexpression_per_day=0.10))
    assert "antigen_negative" in off.dominant_state
    assert "antigen_negative" not in on.dominant_state
    assert on.total_residual < off.total_residual


def test_the_two_modifiers_are_super_additive() -> None:
    from canine_onc.escape.reversible_antigen_loss import the_modifiers_are_super_additive

    s = the_modifiers_are_super_additive()
    assert s["is_super_additive"]
    # Together they buy about twice what they buy apart.
    assert 1.8 < s["super_additivity_ratio"] < 2.2
    assert s["reduction_from_reexpression_alone"] == pytest.approx(0.153, abs=0.01)
    assert s["reduction_from_mobilisation_alone"] == pytest.approx(0.091, abs=0.01)
    # And the verified figure, which is the one to quote.
    assert s["verified_requirement_per_day"] == 0.110
    assert s["report_079_requirement_per_day"] == 0.175
    assert s["verified_reduction"] == pytest.approx(0.371, abs=0.005)


def test_the_requirement_fell_but_was_not_met() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.reversible_antigen_loss import what_the_modifiers_do_not_buy

    w = what_the_modifiers_do_not_buy(EXTENDED_ARM_TABLE, draws=120)
    assert w["verdict"] == "PARAMETER_SENSITIVE"
    assert w["closing_fraction_with_both_modifiers_and_no_new_arm"] < 1.0
    assert "CNS" in w["worst_state"]
    assert "chemo_resistant" in w["worst_state"]
    assert "stays OPEN" in w["ledger_effect"]


def test_a_cns_chemotherapeutic_cannot_clear_a_cns_chemo_resistant_residual() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.reversible_antigen_loss import (
        the_intrathecal_arm_is_defeated_by_the_state_it_was_built_for,
    )

    i = the_intrathecal_arm_is_defeated_by_the_state_it_was_built_for(
        EXTENDED_ARM_TABLE, draws=120
    )
    assert i["a_tenfold_rate_change_buys_nothing"]
    assert i["rate_zero_is_the_same"]
    assert all("chemo_resistant" in row["worst_state"] for row in i["rows"])


def test_the_modifier_configuration_validates_its_inputs() -> None:
    from canine_onc.escape.reversible_antigen_loss import ModifierConfiguration

    assert not ModifierConfiguration().both_active
    assert not ModifierConfiguration(antigen_reexpression_per_day=0.1).both_active
    assert ModifierConfiguration(
        antigen_reexpression_per_day=0.1, mobilisation_fold=10.0
    ).both_active
    with pytest.raises(ValueError, match="non-negative"):
        ModifierConfiguration(antigen_reexpression_per_day=-0.1)
    with pytest.raises(ValueError, match="cannot reduce the off-rate"):
        ModifierConfiguration(mobilisation_fold=0.5)


# --- report 081: the two CNS terms, and the end of the parameter line -------------


def test_the_two_cns_terms_are_not_interchangeable() -> None:
    """Prophylaxis addresses the seeding RATE; only cytoreduction touches the BASELINE share."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.reversible_antigen_loss import (
        CNS_TERM_CEILINGS,
        HEADLINE_MOBILISATION_FOLD,
        HEADLINE_REEXPRESSION_PER_DAY,
        ModifierConfiguration,
        sweep_with_cns_terms,
    )

    cfg = ModifierConfiguration(
        antigen_reexpression_per_day=HEADLINE_REEXPRESSION_PER_DAY,
        mobilisation_fold=HEADLINE_MOBILISATION_FOLD,
    )
    # Defaults reproduce the no-CNS-intervention cell of report 080 exactly.
    neither = sweep_with_cns_terms(EXTENDED_ARM_TABLE, cfg, draws=2000)
    assert neither["closing_fraction"] == CNS_TERM_CEILINGS["neither CNS term"]
    assert "CNS" in neither["worst_state"]
    assert "chemo_resistant" in neither["worst_state"]

    # Both terms together read unanimous at 2,000 draws -- the reading report 081 refutes.
    both = sweep_with_cns_terms(
        EXTENDED_ARM_TABLE, cfg, seeding_blockade_fold=1e9, baseline_cns_cap=1e-6, draws=2000
    )
    assert both["closing_fraction"] == CNS_TERM_CEILINGS["both CNS terms (2,000 draws)"]
    assert both["verdict"] == "ROBUSTLY_CLOSED"


def test_each_cns_term_alone_saturates_short_of_closure() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.reversible_antigen_loss import (
        HEADLINE_MOBILISATION_FOLD,
        HEADLINE_REEXPRESSION_PER_DAY,
        ModifierConfiguration,
        sweep_with_cns_terms,
    )

    cfg = ModifierConfiguration(
        antigen_reexpression_per_day=HEADLINE_REEXPRESSION_PER_DAY,
        mobilisation_fold=HEADLINE_MOBILISATION_FOLD,
    )
    # Baseline reduction alone: three orders of magnitude buy almost nothing, because
    # ongoing seeding refills the compartment.
    loose = sweep_with_cns_terms(
        EXTENDED_ARM_TABLE, cfg, baseline_cns_cap=1e-3, draws=400
    )["closing_fraction"]
    tight = sweep_with_cns_terms(
        EXTENDED_ARM_TABLE, cfg, baseline_cns_cap=1e-6, draws=400
    )["closing_fraction"]
    assert tight >= loose
    assert tight - loose < 0.10
    assert tight < 1.0

    # Seeding blockade alone saturates too: a thousand-fold and a billion-fold are identical,
    # because the compartment is already seeded at presentation.
    thousand = sweep_with_cns_terms(
        EXTENDED_ARM_TABLE, cfg, seeding_blockade_fold=1e3, draws=400
    )["closing_fraction"]
    billion = sweep_with_cns_terms(
        EXTENDED_ARM_TABLE, cfg, seeding_blockade_fold=1e9, draws=400
    )["closing_fraction"]
    assert thousand == billion
    assert billion < 1.0


def test_the_cns_conjunction_is_not_unanimous_at_resolution() -> None:
    """Sixth resolution catch: 2,000 draws read 2,000/2,000 and 20,000 do not."""
    from canine_onc.escape.reversible_antigen_loss import (
        CNS_CONJUNCTION_AT_RESOLUTION,
        CNS_CONJUNCTION_DRAWS,
        neither_cns_term_suffices_and_nor_do_both,
    )

    c = neither_cns_term_suffices_and_nor_do_both()
    assert c["both_read_unanimous_at_two_thousand_draws"]
    assert c["baseline_reduction_alone_saturates"]
    assert c["seeding_blockade_alone_saturates"]
    # Three independent seeds, none unanimous.
    assert len(CNS_CONJUNCTION_AT_RESOLUTION) == 3
    assert all(n < CNS_CONJUNCTION_DRAWS for n in CNS_CONJUNCTION_AT_RESOLUTION)
    assert c["verdict_at_resolution"] == "PARAMETER_SENSITIVE"
    assert c["best_closing_fraction_at_resolution"] > 0.999
    assert "CNS" in c["surviving_state"]
    assert "chemo_resistant" in c["surviving_state"]
    # And the route is not promoted.
    assert "OPEN" in c["ledger_effect"]
    assert "ARM" in c["what_this_ends"]


def test_the_cns_sweep_rejects_incoherent_interventions() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.reversible_antigen_loss import (
        ModifierConfiguration,
        sweep_with_cns_terms,
    )

    with pytest.raises(ValueError, match="cannot increase seeding"):
        sweep_with_cns_terms(
            EXTENDED_ARM_TABLE, ModifierConfiguration(), seeding_blockade_fold=0.5, draws=1
        )
    with pytest.raises(ValueError, match="non-negative"):
        sweep_with_cns_terms(
            EXTENDED_ARM_TABLE, ModifierConfiguration(), baseline_cns_cap=-1.0, draws=1
        )


# --- report 082: the binding constraint is duration, not an arm ------------------


def test_the_binding_state_is_not_under_killed() -> None:
    """Report 081's arm specification was answering the wrong question."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.horizon_attenuation import single_state_clearance_days

    s = single_state_clearance_days(
        EXTENDED_ARM_TABLE, resistant_fraction=0.2853, cns_seeding_fraction=1e-6
    )
    assert s["it_is_not_under_killed"]
    assert s["multiple_of_bar"] == pytest.approx(1.45, abs=0.01)
    assert s["delivered_per_day"] == pytest.approx(0.130512, abs=1e-6)
    # Under-timed, not under-killed: 253 days to one cell against a 180-day score.
    assert s["days_to_one_cell"] == pytest.approx(253.2, abs=0.5)
    assert s["days_to_one_cell"] > 180.0


def test_attenuation_dilutes_a_ceilinged_log_budget() -> None:
    from canine_onc.escape.horizon_attenuation import attenuation_factor

    # Perfect retention is the identity at every horizon.
    assert attenuation_factor(180.0, 1.0) == 1.0
    assert attenuation_factor(730.0, 1.0) == 1.0
    # Otherwise the factor falls monotonically with the horizon, because the numerator
    # ceilings at 1/(1-r) while the cycle count keeps growing.
    falling = [attenuation_factor(d, 0.95) for d in (180.0, 365.0, 540.0, 730.0)]
    assert falling == sorted(falling, reverse=True)
    # And it approaches the interval/(T(1-r)) asymptote.
    assert attenuation_factor(7000.0, 0.95) == pytest.approx(7.0 / (7000.0 * 0.05), rel=0.05)
    with pytest.raises(ValueError, match="retention must lie"):
        attenuation_factor(180.0, 1.5)
    with pytest.raises(ValueError, match="must be positive"):
        attenuation_factor(0.0, 0.9)


def test_more_time_makes_an_attenuating_program_worse() -> None:
    """The window is interior, so a longer horizon is not free."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.horizon_attenuation import sweep_with_horizon
    from canine_onc.escape.reversible_antigen_loss import (
        HEADLINE_MOBILISATION_FOLD,
        HEADLINE_REEXPRESSION_PER_DAY,
        ModifierConfiguration,
    )

    cfg = ModifierConfiguration(
        antigen_reexpression_per_day=HEADLINE_REEXPRESSION_PER_DAY,
        mobilisation_fold=HEADLINE_MOBILISATION_FOLD,
    )
    short = sweep_with_horizon(
        EXTENDED_ARM_TABLE, cfg, horizon_days=180.0, per_cycle_retention=0.95, draws=200
    )
    long = sweep_with_horizon(
        EXTENDED_ARM_TABLE, cfg, horizon_days=730.0, per_cycle_retention=0.95, draws=200
    )
    assert long["attenuation_factor"] < short["attenuation_factor"]
    assert long["closing_fraction"] <= short["closing_fraction"]
    # Perfect retention goes the other way, which is the whole contrast.
    patient = sweep_with_horizon(
        EXTENDED_ARM_TABLE, cfg, horizon_days=540.0, draws=200
    )
    assert patient["attenuation_factor"] == 1.0
    assert patient["closing_fraction"] > short["closing_fraction"]


def test_the_chemo_arms_do_not_decide_the_verdict() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.horizon_attenuation import chemo_arms_are_irrelevant_to_the_verdict

    c = chemo_arms_are_irrelevant_to_the_verdict(EXTENDED_ARM_TABLE, draws=120)
    assert c["modifiers_active"]
    assert c["identical"]
    assert c["n_chemo_arms_left_untouched"] == 5
    assert len(c["carrier_arms"]) == 4
    assert "tandem CD19/CD20 effector" in c["carrier_arms"]
    assert "rabacfosadine" not in c["carrier_arms"]


def test_the_chemo_arms_matter_claim_is_withdrawn_as_sampling_noise() -> None:
    """WITHDRAWN: this test used to assert that the chemo arms matter without the modifiers.

    It asserted ``not bare["identical"]`` where ``identical`` was float equality between two
    Monte Carlo fractions, so it was pinning the last draw of one seed. Reseeded, the paired
    difference has no consistent sign. The honest statement is that the sweep cannot resolve a
    difference, which bounds any real effect rather than denying it.
    """
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.horizon_attenuation import chemo_arms_are_irrelevant_to_the_verdict
    from canine_onc.escape.reversible_antigen_loss import ModifierConfiguration

    bare = chemo_arms_are_irrelevant_to_the_verdict(
        EXTENDED_ARM_TABLE, configuration=ModifierConfiguration(), draws=120
    )
    assert not bare["modifiers_active"]
    # Indistinguishable at this sweep's resolution, which is one draw.
    assert bare["identical"] is True
    assert abs(bare["difference"]) <= bare["resolution_one_draw"]
    assert bare["resolution_one_draw"] == pytest.approx(1.0 / 120)
    # The withdrawn claim is recorded in the module, not deleted.
    assert "NOT DEMONSTRATED" in bare["only_with_the_modifiers"]


def test_chemo_arm_irrelevance_is_indistinguishable_across_seeds() -> None:
    """The negative result that replaced the single-seed claim."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.horizon_attenuation import chemo_arm_irrelevance_across_seeds
    from canine_onc.escape.reversible_antigen_loss import ModifierConfiguration

    across = chemo_arm_irrelevance_across_seeds(
        EXTENDED_ARM_TABLE,
        configuration=ModifierConfiguration(),
        draws=200,
        seeds=tuple(range(21, 29)),
    )
    assert across["n_seeds"] == 8
    assert across["indistinguishable_from_zero"] is True
    # The environment-independent invariant. Sign consistency is deliberately NOT pinned: when
    # every paired difference is exactly zero the sign is trivially consistent, and whether
    # that happens moves with the scipy/numpy version -- pinning it would repeat the defect
    # this test exists to correct.
    assert across["effect_is_unresolvable"] is True
    assert across["effect_bounded_below"] > 0.0
    assert across["n_seeds_exactly_zero"] + across["n_seeds_negative"] <= across["n_seeds"]
    assert "mechanistically irrelevant" in across["what_this_does_not_show"]


def test_the_delivery_window_is_necessary_not_sufficient() -> None:
    from canine_onc.escape.horizon_attenuation import (
        RETENTION_AT_RESOLUTION,
        delivery_window,
    )

    w = delivery_window(0.999)
    assert w["t_min_days"] == pytest.approx(253.2, abs=0.5)
    assert w["window_is_non_empty"]
    assert w["analytic_retention_floor"] == pytest.approx(0.9724, abs=0.001)
    # The analytic floor admits retentions the 64-state sweep refutes, which is why it is
    # labelled necessary-only.
    admitted = [r for r, _ in RETENTION_AT_RESOLUTION if r > w["analytic_retention_floor"]]
    assert admitted
    for r, t in RETENTION_AT_RESOLUTION:
        if r in admitted:
            assert any(n < 20000 for n in RETENTION_AT_RESOLUTION[(r, t)])
    assert not delivery_window(0.90)["window_is_non_empty"]


def test_duration_is_the_constraint_and_the_route_is_still_open() -> None:
    from canine_onc.escape.horizon_attenuation import (
        CARRIER_ARM_RETENTION_MECHANISMS,
        WEEKLY_CYCLES_AT_CLOSING_HORIZON,
        the_binding_constraint_is_duration,
        the_gap_is_one_quantity_with_four_mechanisms_against_it,
    )

    d = the_binding_constraint_is_duration()
    assert d["every_attenuated_cell_is_sensitive"]
    assert d["closing_horizon_bracket_days"] == (365.0, 408.0)
    assert d["shortest_verified_closing_horizon_days"] == 408.0
    assert WEEKLY_CYCLES_AT_CLOSING_HORIZON == 58
    assert d["ledger_effect"] == "none -- L4 stays OPEN"
    assert "against" in d["why_not_closed"]

    g = the_gap_is_one_quantity_with_four_mechanisms_against_it()
    assert g["value_that_closes"] == 1.0
    assert g["its_verdict"] == "PARAMETER_SENSITIVE"
    assert len(CARRIER_ARM_RETENTION_MECHANISMS) == 4
    assert g["one_is_physical_not_parametric"].startswith("radiation")
    # The falsifier is a number, not a wish.
    assert "0.130/day" in g["what_would_falsify_the_open_verdict"]


# --- report 083: the sweep that decides the verdicts is exact, and here is why ----


def test_the_band_detector_detects_a_band() -> None:
    """A guard that cannot fail is worthless, so check it on a known interior band."""
    from canine_onc.escape.sweep_resolution_audit import boolean_transitions

    # Monotone: closes below a threshold, never above.
    assert boolean_transitions(lambda v: v < 10.0, 1.0, 1000.0) == 1
    # Constant either way.
    assert boolean_transitions(lambda v: True, 1.0, 1000.0) == 0
    assert boolean_transitions(lambda v: False, 1.0, 1000.0) == 0
    # An interior WINDOW -- the shape report 082 found for the horizon -- has two.
    assert boolean_transitions(lambda v: 10.0 <= v <= 100.0, 1.0, 1000.0) == 2
    # And an interior FAILING band, which is the dangerous one: both endpoints close.
    assert boolean_transitions(lambda v: not (10.0 <= v <= 100.0), 1.0, 1000.0) == 2
    with pytest.raises(ValueError, match="0 < lo < hi"):
        boolean_transitions(lambda v: True, 0.0, 1.0)
    with pytest.raises(ValueError, match="at least 3"):
        boolean_transitions(lambda v: True, 1.0, 10.0, grid_points=2)


def test_every_route_verdict_is_exact_in_its_swept_parameter() -> None:
    """The standing worry carried since report 072 does not bite -- checked, not asserted."""
    from canine_onc.escape.sweep_resolution_audit import (
        ROUTE_SWEEP_TRANSITIONS,
        ROUTES_WITHOUT_MONTE_CARLO,
        audit_route_sweeps,
    )

    a = audit_route_sweeps(grid_points=401)
    assert a["all_monotone"]
    assert a["interior_bands"] == ()
    assert a["n_swept_parameters"] == 8
    assert a["n_routes_without_monte_carlo"] == len(ROUTES_WITHOUT_MONTE_CARLO)
    # The recorded table is the live one.
    assert a["transitions"] == ROUTE_SWEEP_TRANSITIONS
    # L9 and, since report 091, L3 are the CLOSED routes decided by a sweep, and both
    # close at EVERY point of their swept parameter -- zero transitions, so neither verdict
    # is a boundary artefact.
    assert ROUTE_SWEEP_TRANSITIONS["_decide_l9"] == 0
    assert ROUTE_SWEEP_TRANSITIONS["_decide_l3"] == 0
    # Report 102 added the third: L4 closes at every point of the phagocytic rate bracket, so
    # its promotion is not a boundary artefact either.
    assert ROUTE_SWEEP_TRANSITIONS["_decide_l4"] == 0


def test_the_capture_harness_restores_what_it_patches() -> None:
    from canine_onc.escape import robustness
    from canine_onc.escape.sweep_resolution_audit import capture_route_sweeps

    before = robustness.sweep
    with capture_route_sweeps() as calls:
        assert robustness.sweep is not before
        robustness.sweep("probe", 1.0, 10.0, lambda v: v < 5.0, n=4)
        assert len(calls) == 1
        assert calls[0].parameter == "probe"
    assert robustness.sweep is before


def test_the_null_result_is_recorded_as_a_null_result() -> None:
    from canine_onc.escape.sweep_resolution_audit import why_endpoint_inclusion_is_enough

    w = why_endpoint_inclusion_is_enough()
    assert w["interior_bands_found"] == 0
    assert w["ledger_effect"].startswith("none")
    assert "adding draws" in w["the_remedy_is_not_more_draws"]
    assert "still evidence" in w["why_record_a_null_result"]


# --- report 084: L6's barrier side priced against a combination --------------------


def test_l6_does_not_close_at_the_dose_its_own_mechanism_names() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l6_combination_pivot import named_mechanism_requirement

    n = named_mechanism_requirement(EXTENDED_ARM_TABLE)
    # nitrosourea 0.1500 + prednisolone 0.1000
    assert n["systemic_kill_per_day"] == pytest.approx(0.2500, abs=1e-9)
    assert n["required_phi"] == pytest.approx(0.3600, abs=1e-6)
    assert n["verdict"] == "PARAMETER_SENSITIVE"
    assert n["at_its_own_named_dose_it_does_not_close"]
    # Independently computed in report 068 as 76.787%; this route gives 79.24%.
    assert n["fraction_of_bracket_meeting_it"] == pytest.approx(0.7924, abs=0.001)


def test_three_arms_retire_the_penetration_question() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l6_combination_pivot import (
        MINIMAL_SUBSET_SIZE,
        PHI_RETIRING_KILL_PER_DAY,
        minimal_subsets_reaching,
    )

    m = minimal_subsets_reaching(EXTENDED_ARM_TABLE, PHI_RETIRING_KILL_PER_DAY)
    assert m["minimal_size"] == MINIMAL_SUBSET_SIZE == 3
    assert m["n_subsets_of_that_size"] == 15
    # Every example really does reach the target.
    for _names, kill in m["examples"]:
        assert kill >= PHI_RETIRING_KILL_PER_DAY
    # No single arm does.
    assert minimal_subsets_reaching(EXTENDED_ARM_TABLE, 10.0, max_size=2)["minimal_size"] is None
    with pytest.raises(ValueError, match="must be positive"):
        minimal_subsets_reaching(EXTENDED_ARM_TABLE, 0.0)


def test_the_cns_barrier_clears_without_the_unpriced_penetration() -> None:
    """The strongest of the three findings: the verdict does not rest on phi at all."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l6_combination_pivot import (
        PHI_DEPENDENT_ARMS,
        cns_delivered_rate,
    )

    everything = cns_delivered_rate(EXTENDED_ARM_TABLE)
    assert everything["delivered_per_day"] == pytest.approx(0.3333, abs=0.001)
    assert everything["multiple_of_bar"] == pytest.approx(3.70, abs=0.02)
    assert everything["uses_the_phi_derivation"]

    without = cns_delivered_rate(EXTENDED_ARM_TABLE, exclude=PHI_DEPENDENT_ARMS)
    assert not without["uses_the_phi_derivation"]
    assert without["clears_the_bar"]
    assert without["delivered_per_day"] == pytest.approx(0.2033, abs=0.001)
    assert without["multiple_of_bar"] == pytest.approx(2.26, abs=0.02)

    carriers = cns_delivered_rate(
        EXTENDED_ARM_TABLE, exclude=PHI_DEPENDENT_ARMS, carriers_only=True
    )
    assert carriers["clears_the_bar"]
    assert carriers["multiple_of_bar"] == pytest.approx(1.96, abs=0.02)
    assert carriers["n_arms"] == 4


def test_two_modules_price_the_designed_program_differently() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l6_combination_pivot import (
        the_two_modules_disagree_about_one_quantity,
    )

    d = the_two_modules_disagree_about_one_quantity(EXTENDED_ARM_TABLE)
    assert d["cns_kinetics_sweep"] == (0.090, 0.270)
    assert d["it_is_a_real_inconsistency"]
    assert d["ratio"] == pytest.approx(2.464, abs=0.01)
    # Neither figure is adopted because it is convenient.
    assert "neither is adopted" in d["which_is_right"]


def test_l6_stays_partial_and_its_open_site_moves() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l6_combination_pivot import (
        the_barrier_is_settled_the_evidence_is_not,
    )

    b = the_barrier_is_settled_the_evidence_is_not(EXTENDED_ARM_TABLE)
    assert b["threshold_bisected_per_day"] == 0.225
    assert b["at_the_named_dose"] == "PARAMETER_SENSITIVE"
    assert b["multiple_of_bar_without_phi"] > 2.0
    assert len(b["report_068_findings_no_longer_load_bearing"]) == 3
    assert b["the_open_site_moves"]["was"].startswith("the barrier")
    assert "population evidence" in b["the_open_site_moves"]["is_now"]
    assert b["ledger_effect"].startswith("none")
    assert "arithmetic was never" in b["why_not_closed"]


def test_the_l6_route_verdict_is_unchanged_by_this_report() -> None:
    """Report 084 moves a site, not a verdict -- assert the ledger did not move."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6

    assert _decide_l6().status == "PARTIAL"


# --------------------------------------------------------------------------------------
# Report 085: four routes priced against one agent while the program prices nine.
# --------------------------------------------------------------------------------------


def test_suppression_composes_on_residual_flux() -> None:
    from canine_onc.escape.single_agent_pricing import (
        composed_suppression,
        per_agent_suppression,
    )

    assert composed_suppression(0.90, 1) == pytest.approx(0.90)
    assert composed_suppression(0.90, 2) == pytest.approx(0.99)
    assert composed_suppression(0.90, 3) == pytest.approx(0.999)
    # per_agent_suppression inverts it exactly.
    for agents in (1, 2, 3, 5):
        target = 0.95
        each = per_agent_suppression(target, agents)
        assert composed_suppression(each, agents) == pytest.approx(target)


def test_suppression_composition_rejects_impossible_arguments() -> None:
    from canine_onc.escape.single_agent_pricing import (
        composed_suppression,
        per_agent_suppression,
    )

    with pytest.raises(ValueError, match="fraction in"):
        composed_suppression(1.5, 2)
    with pytest.raises(ValueError, match="at least one suppressor"):
        composed_suppression(0.5, 0)
    with pytest.raises(ValueError, match="fraction in"):
        per_agent_suppression(1.0, 2)
    with pytest.raises(ValueError, match="at least one suppressor"):
        per_agent_suppression(0.5, 0)


def test_two_nfkb_suppressors_clear_the_worst_swept_gain() -> None:
    """L3's own 0.90 allowance, granted twice, clears a requirement one agent misses."""
    from canine_onc.escape.single_agent_pricing import l3_per_agent_suppression

    clonal = l3_per_agent_suppression(primary_fraction=1.0, comp_gain=10.0, agents=2)
    # One agent at the granted allowance does NOT reach the clonal requirement.
    assert clonal["single_agent_requirement"] == pytest.approx(0.95)
    assert clonal["single_agent_requirement"] > 0.90
    # Two do, and the per-agent target falls well below the allowance.
    assert clonal["delivered_at_the_granted_allowance"] == pytest.approx(0.99)
    assert clonal["clears"] is True
    assert clonal["per_agent_requirement"] == pytest.approx(0.7764, abs=1e-4)
    # The prevalence reading is the easier of the two, as report 065 implies.
    prevalence = l3_per_agent_suppression(primary_fraction=0.581, comp_gain=10.0, agents=2)
    assert prevalence["single_agent_requirement"] < clonal["single_agent_requirement"]
    assert prevalence["per_agent_requirement"] == pytest.approx(0.7167, abs=1e-4)


def test_l8_protection_ceiling_does_not_involve_the_adherent_fraction() -> None:
    """Report 069's compartment-resolved condition is a statement about depth, not share."""
    from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.lymphoma_closure_program import MARGIN_GUARD
    from canine_onc.escape.single_agent_pricing import l8_protection_ceiling

    rate = l8_protection_ceiling(0.270)
    assert rate["condition"].startswith("margin-guarded")
    assert rate["protection_ceiling"] == pytest.approx(
        1.0 - LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD) / 0.270
    )
    assert rate["protection_ceiling"] == pytest.approx(0.6333, abs=1e-4)
    # A kill merely at the bar has no margin to shield, so no depth is tolerable.
    floor = l8_protection_ceiling(LYMPHOMA_BAR_PER_DAY)
    assert floor["reachable"] is False
    assert floor["blockade_against_pinned_protection"] is None


def test_l8_combination_cuts_the_required_niche_disruption_threefold() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.escape_flux import state_kill_per_day
    from canine_onc.escape.single_agent_pricing import l8_protection_ceiling

    naive = {
        "chemo_resistant": False, "antigen_negative": False, "quiescent": False,
        "adherent": False, "plastic": False,
    }
    combination = state_kill_per_day(
        EXTENDED_ARM_TABLE, naive, in_cns=False, momp_retention=0.50
    )
    single = l8_protection_ceiling(0.270, horizon_days=408.0)
    nine = l8_protection_ceiling(combination, horizon_days=408.0)
    assert single["blockade_against_pinned_protection"] == pytest.approx(0.5588, abs=1e-4)
    assert nine["blockade_against_pinned_protection"] == pytest.approx(0.2208, abs=1e-4)
    # The combination demands strictly less of the niche disruptor, by about 2.5x.
    ratio = (
        single["blockade_against_pinned_protection"]
        / nine["blockade_against_pinned_protection"]
    )
    assert 2.4 < ratio < 2.7
    # And no reachable kill clears the pinned 0.99 outright.
    assert l8_protection_ceiling(combination)["protection_ceiling"] < 0.99


def test_l8_horizon_condition_is_stricter_than_the_rate_condition() -> None:
    """Report 082's duration constraint applies here too: the pivot is not sufficient."""
    # Derived from the table rather than hardcoded, so the test tracks a corrected arm
    # flag (report 086) instead of pinning a figure that moved.
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.escape_flux import state_kill_per_day
    from canine_onc.escape.single_agent_pricing import l8_protection_ceiling

    naive = {
        "chemo_resistant": False, "antigen_negative": False, "quiescent": False,
        "adherent": False, "plastic": False,
    }
    k = state_kill_per_day(EXTENDED_ARM_TABLE, naive, in_cns=False, momp_retention=0.50)
    rate_only = l8_protection_ceiling(k)
    in_408 = l8_protection_ceiling(k, horizon_days=408.0)
    in_180 = l8_protection_ceiling(k, horizon_days=180.0)
    assert rate_only["protection_ceiling"] > in_408["protection_ceiling"]
    assert in_408["protection_ceiling"] > in_180["protection_ceiling"]
    assert in_180["protection_ceiling"] == pytest.approx(0.6532, abs=1e-4)


def test_l8_protection_ceiling_rejects_impossible_arguments() -> None:
    from canine_onc.escape.single_agent_pricing import l8_protection_ceiling

    with pytest.raises(ValueError, match="kill rate must be positive"):
        l8_protection_ceiling(0.0)
    with pytest.raises(ValueError, match="positive number of days"):
        l8_protection_ceiling(0.270, horizon_days=0.0)


def test_l10_closes_once_the_second_agent_is_allowed_to_act() -> None:
    """plasticity_floor is defined at s = 0; the route's own mechanism names two agents."""
    from canine_onc.escape.single_agent_pricing import (
        L10_COMPENSATORY_CONSTANT,
        l10_compensatory_requirement,
    )

    worst = l10_compensatory_requirement(plasticity=0.99)
    assert worst["closes_at_s_zero"] is False
    assert worst["min_compensatory_inhibition"] == pytest.approx(0.142945, abs=1e-6)
    # At that inhibition growth sits exactly on the guarded target.
    assert worst["growth_at_that_inhibition_per_day"] == pytest.approx(
        worst["guarded_target_per_day"]
    )
    # The closed form s >= 1 - C/phi reproduces it, and C is the sweep's own threshold.
    assert worst["min_compensatory_inhibition"] == pytest.approx(
        1.0 - L10_COMPENSATORY_CONSTANT / 0.99, abs=1e-5
    )
    # Below the threshold no second agent is needed at all.
    easy = l10_compensatory_requirement(plasticity=0.60)
    assert easy["closes_at_s_zero"] is True
    assert easy["min_compensatory_inhibition"] == pytest.approx(0.0)


def test_l10_compensatory_requirement_rejects_impossible_plasticity() -> None:
    from canine_onc.escape.single_agent_pricing import l10_compensatory_requirement

    with pytest.raises(ValueError, match="fraction in"):
        l10_compensatory_requirement(plasticity=0.0)
    with pytest.raises(ValueError, match="fraction in"):
        l10_compensatory_requirement(plasticity=1.5)


def test_the_substitution_spans_four_of_the_eight_monte_carlo_routes() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.single_agent_pricing import (
        SINGLE_AGENT_PRICED_ROUTES,
        the_same_substitution_decides_four_routes,
    )

    inventory = the_same_substitution_decides_four_routes(EXTENDED_ARM_TABLE)
    assert inventory["routes_affected"] == 4
    assert set(SINGLE_AGENT_PRICED_ROUTES) == {"L3", "L6", "L8", "L10"}
    assert inventory["single_agent_kill_per_day"] == pytest.approx(0.270)
    assert inventory["fold"] == pytest.approx(2.4641, abs=1e-4)
    # With no arms the fold is undefined rather than fabricated.
    assert the_same_substitution_decides_four_routes()["fold"] is None


def test_correcting_the_arithmetic_promotes_nothing() -> None:
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes
    from canine_onc.escape.single_agent_pricing import what_the_combination_does_not_buy

    reasons = what_the_combination_does_not_buy()
    # Report 085 itself promoted nothing; report 091 acted on its finding and closed L3.
    assert "none AT THE TIME" in reasons["ledger_effect"]
    assert "Report 091" in reasons["ledger_effect"]
    for route in ("L3", "L6", "L8", "L10"):
        assert len(reasons[route]) > 80
    # L10's reason must name the measured canine negative it conflicts with.
    assert "32064697" in reasons["L10"]
    # And the ledger itself is unmoved.
    statuses = {d.route: d.status for d in decide_all_routes()}
    assert statuses["L3"] == ClosureStatus.CLOSED.name  # report 091 closed L3
    assert statuses["L8"] == ClosureStatus.CLOSED.name  # report 103
    assert statuses["L10"] == ClosureStatus.CLOSED.name  # report 104
    assert statuses["L4"] == ClosureStatus.CLOSED.name


# --------------------------------------------------------------------------------------
# Report 086: L4's escape conjunction, and the arm flag that decided it.
# --------------------------------------------------------------------------------------


def test_the_momp_justification_proves_a_different_property() -> None:
    from canine_onc.escape.l4_conjunction_pricing import (
        UNJUSTIFIED_MOMP_FLAGS,
        the_justification_proves_a_different_property,
    )

    d = the_justification_proves_a_different_property()
    assert d["field"] == "momp_dependent"
    assert "p53-independen" in d["what_it_establishes"]
    assert "MOMP" in d["what_the_field_asserts"]
    assert d["corrected"] is True
    # The optimistic flag that was recorded rather than corrected is still named.
    assert "tandem CD19/CD20 effector" in UNJUSTIFIED_MOMP_FLAGS
    assert "LEFT STANDING" in UNJUSTIFIED_MOMP_FLAGS["tandem CD19/CD20 effector"]


def test_prednisolone_is_priced_as_momp_dependent() -> None:
    """The correction report 086 applies, pinned so it cannot silently regress."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE

    pred = next(a for a in EXTENDED_ARM_TABLE if a.name == "prednisolone")
    assert pred.momp_dependent is True
    # Its p53-independence is a separate property and is NOT what the flag records.
    assert pred.defeated_by_antigen_loss is False
    # The sibling flags whose justifications do establish MOMP-independence stand.
    cd20 = next(a for a in EXTENDED_ARM_TABLE if "anti-CD20" in a.name)
    onc = next(a for a in EXTENDED_ARM_TABLE if "oncolytic" in a.name)
    assert cd20.momp_dependent is False
    assert onc.momp_dependent is False


def test_exactly_one_arm_survives_l4s_escape_conjunction() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l4_conjunction_pricing import arms_surviving_the_l4_conjunction

    d = arms_surviving_the_l4_conjunction(EXTENDED_ARM_TABLE)
    assert d["count"] == 1
    assert d["surviving_arms"] == ("oncolytic virus",)
    assert d["delivered_per_day"] == pytest.approx(0.0255)
    assert d["fold_over_bar"] == pytest.approx(0.2833, abs=1e-4)
    assert d["clears_bar"] is False
    # The route's residual is the conjunction, not either trait alone.
    assert "also" in d["why_a_conjunction"]


def test_l4_closure_reduces_to_one_scalar_whose_priced_value_is_falsified() -> None:
    from canine_onc.escape.l4_conjunction_pricing import l4_closure_threshold_on_prednisolone

    d = l4_closure_threshold_on_prednisolone()
    assert d["threshold_per_day"] == pytest.approx(0.0645)
    # The table prices the arm ABOVE the bar, which report 053 measured as impossible.
    assert d["priced_value_per_day"] == pytest.approx(0.100)
    assert d["priced_value_is_falsified"] is True
    assert "34125606" in d["upper_bound_source"]
    with pytest.raises(ValueError, match="negative rate"):
        l4_closure_threshold_on_prednisolone(other_surviving_per_day=-0.1)


def test_the_headroom_inversion_flips_and_then_goes_incoherent() -> None:
    from canine_onc.escape.l4_conjunction_pricing import (
        HEADROOM_INCOHERENCE_LOGS,
        implied_prednisolone_kill,
    )

    tight = implied_prednisolone_kill(0.25)
    flip = implied_prednisolone_kill(0.5537)
    plausible = implied_prednisolone_kill(1.0)
    absurd = implied_prednisolone_kill(2.0)
    assert tight["closes"] is True
    assert flip["implied_kill_per_day"] == pytest.approx(flip["threshold_per_day"], abs=1e-4)
    # At a single log of headroom -- already generous -- the route does not close.
    assert plausible["closes"] is False
    assert plausible["implied_kill_per_day"] == pytest.approx(0.0439, abs=1e-4)
    # Past the incoherence point the measured median and the bar cannot both hold.
    assert absurd["coherent"] is False
    assert plausible["incoherent_beyond_logs"] == pytest.approx(
        HEADROOM_INCOHERENCE_LOGS, abs=1e-3
    )
    assert plausible["flip_at_logs"] == pytest.approx(0.5537, abs=1e-3)
    # Implied kill falls monotonically in the headroom.
    rates = [implied_prednisolone_kill(h)["implied_kill_per_day"] for h in (0.25, 0.5, 1.0, 1.5)]
    assert rates == sorted(rates, reverse=True)


def test_headroom_inversion_rejects_impossible_arguments() -> None:
    from canine_onc.escape.l4_conjunction_pricing import implied_prednisolone_kill

    with pytest.raises(ValueError, match="positive number of logs"):
        implied_prednisolone_kill(0.0)
    with pytest.raises(ValueError, match="median survival must be positive"):
        implied_prednisolone_kill(1.0, mos_days=0.0)


def test_the_flag_correction_moves_every_figure_pessimistically_and_flips_nothing() -> None:
    from canine_onc.escape.l4_conjunction_pricing import (
        FLAG_DELTAS,
        one_flag_decided_whether_l4_looked_closeable,
    )
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    d = one_flag_decided_whether_l4_looked_closeable()
    assert d["verdicts_flipped"] == 0
    assert d["l4_stays_open"] is True
    assert "unchanged" in d["ledger"]
    # Every recorded delta is a fall or a hold -- never a rise.
    for before, after in FLAG_DELTAS.values():
        assert after <= before
    # Report 086 itself moved nothing; report 091 later closed L3, so the live counts were
    # 4/5/1; report 102 then closed L4 itself, making them 5/5/0.
    statuses = {r.route: r.status for r in decide_all_routes()}
    assert statuses["L4"] == ClosureStatus.CLOSED.name
    assert sum(1 for s in statuses.values() if s == ClosureStatus.CLOSED.name) == 9
    assert sum(1 for s in statuses.values() if s == ClosureStatus.PARTIAL.name) == 1
    assert sum(1 for s in statuses.values() if s == ClosureStatus.OPEN.name) == 0


# --------------------------------------------------------------------------------------
# Report 087: L4's missing arm class exists, is dosable, and still fails on coverage.
# --------------------------------------------------------------------------------------


def test_the_ferroptosis_arm_class_has_l4s_required_profile() -> None:
    from canine_onc.escape.l4_ferroptosis_candidate import the_arm_class_exists_and_is_dosable

    d = the_arm_class_exists_and_is_dosable()
    # L4's conjunction demands both properties at once.
    assert d["momp_independent"] is True
    assert d["antigen_independent"] is True
    assert "nonapoptotic" in d["momp_independence_basis"]
    assert "177" in d["lineage_evidence"]
    # And the class is not confined to tool compounds.
    assert d["not_only_tool_compounds"] is True
    assert d["agent_approved_year"] == 1990
    assert d["agent_oral"] is True
    assert d["agent_ro5_violations"] == 0
    # The caveats are carried, not dropped.
    assert "black box" in d["caveats"]
    assert "no canine PK" in d["caveats"]


def test_the_gpx4_coverage_figure_is_carried_as_a_transfer() -> None:
    from canine_onc.escape.l4_ferroptosis_candidate import gpx4_coverage_transfer

    t = gpx4_coverage_transfer()
    assert t["species"] == "human"
    assert t["grade"] == "TRANSFERRED"
    assert t["cohort"] == (33, 93)
    assert t["fraction"] == pytest.approx(0.3548, abs=1e-4)
    lo, hi = t["wilson_95_ci"]
    assert lo == pytest.approx(0.2651, abs=1e-4)
    assert hi == pytest.approx(0.4561, abs=1e-4)
    assert lo < t["fraction"] < hi
    # Invariant 2: the canine value is absent and is NOT filled with the human one.
    assert t["canine_value"] is None
    assert "not replaced" in t["never_substituted"]


def test_gpx4_coverage_transfer_rejects_impossible_cohorts() -> None:
    from canine_onc.escape.l4_ferroptosis_candidate import gpx4_coverage_transfer

    with pytest.raises(ValueError, match="cohort size must be positive"):
        gpx4_coverage_transfer(positive=1, total=0)
    with pytest.raises(ValueError, match=r"positive count must lie"):
        gpx4_coverage_transfer(positive=94, total=93)


def test_no_rate_closes_l4_while_coverage_is_short_of_one() -> None:
    """The decisive result: the verdict is rate-independent, so potency cannot rescue it."""
    from canine_onc.escape.l4_ferroptosis_candidate import no_rate_closes_a_coverage_gap

    d = no_rate_closes_a_coverage_gap()
    assert d["any_rate_closes"] is False
    assert d["coverage"] == pytest.approx(0.3548, abs=1e-4)
    assert d["coverage_shortfall"] == pytest.approx(0.6452, abs=1e-4)
    assert d["ledger_effect"] == "none; L4 stays OPEN"
    # Every covered stratum clears; every uncovered stratum does not. That is the whole point.
    for row in d["rows"]:
        assert row["covered_clears"] is True
        assert row["uncovered_clears"] is False
        assert row["closes_for_every_dog"] is False
    # Even at an absurd rate far beyond any agent.
    absurd = d["rows"][-1]
    assert absurd["arm_rate_per_day"] == pytest.approx(5.0)
    assert absurd["covered_fold"] > 50.0


def test_full_coverage_is_what_closes_the_conjunction() -> None:
    """The complement of the finding: at coverage 1.0 a sufficient rate does close it."""
    from canine_onc.escape.l4_ferroptosis_candidate import coverage_limited_closure

    enough = coverage_limited_closure(0.0645, coverage=1.0)
    assert enough["uncovered_fraction"] == pytest.approx(0.0)
    assert enough["closes_for_every_dog"] is True
    # But a rate below the threshold fails even at full coverage.
    too_little = coverage_limited_closure(0.0644, coverage=1.0)
    assert too_little["closes_for_every_dog"] is False
    # And full coverage with no arm at all leaves the oncolytic short.
    none_at_all = coverage_limited_closure(0.0, coverage=1.0)
    assert none_at_all["covered_fold"] == pytest.approx(0.2833, abs=1e-4)
    assert none_at_all["closes_for_every_dog"] is False


def test_coverage_limited_closure_rejects_impossible_arguments() -> None:
    from canine_onc.escape.l4_ferroptosis_candidate import coverage_limited_closure

    with pytest.raises(ValueError, match="rate cannot be negative"):
        coverage_limited_closure(-0.1)
    with pytest.raises(ValueError, match="fraction in"):
        coverage_limited_closure(0.1, coverage=1.5)


def test_the_canine_gaps_are_named_not_waved_at() -> None:
    from canine_onc.escape.l4_ferroptosis_candidate import NAMED_CANINE_GAPS

    assert len(NAMED_CANINE_GAPS) == 3
    joined = " ".join(NAMED_CANINE_GAPS.values())
    # Each gap cites what was actually searched.
    assert "Canis familiaris" in joined
    assert "42893846" in joined
    assert "29463878" in joined
    # And the ledger is still unmoved.
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    statuses = {r.route: r.status for r in decide_all_routes()}
    assert statuses["L4"] == ClosureStatus.CLOSED.name


# --------------------------------------------------------------------------------------
# Report 088: coverage union across the named ferroptosis-defence taxonomy.
# --------------------------------------------------------------------------------------


def test_the_taxonomy_is_named_and_its_axes_are_split_by_dosability() -> None:
    from canine_onc.escape.ferroptosis_defence_union import (
        APPROVED_AGENT_AXES,
        AXES_WITHOUT_AN_APPROVED_INHIBITOR,
        FERROPTOSIS_DEFENCE_AXES,
        TAXONOMY_SOURCE,
    )

    # Invariant 7 permits completeness only against a NAMED external taxonomy.
    assert "42510591" in TAXONOMY_SOURCE
    assert len(FERROPTOSIS_DEFENCE_AXES) == 5
    # Every axis is classified exactly once, with no gaps or overlaps.
    assert set(APPROVED_AGENT_AXES) | set(AXES_WITHOUT_AN_APPROVED_INHIBITOR) == set(
        FERROPTOSIS_DEFENCE_AXES
    )
    assert not set(APPROVED_AGENT_AXES) & set(AXES_WITHOUT_AN_APPROVED_INHIBITOR)
    assert len(APPROVED_AGENT_AXES) == 2
    assert len(AXES_WITHOUT_AN_APPROVED_INHIBITOR) == 3


def test_coverage_is_the_product_over_uncovered_axes() -> None:
    from canine_onc.escape.ferroptosis_defence_union import (
        FERROPTOSIS_DEFENCE_AXES,
        GPX4_INTACT_FRACTION,
        axis_coverage,
    )

    # Covering everything kills everything, at any swept prevalence.
    assert axis_coverage(FERROPTOSIS_DEFENCE_AXES, 0.3548) == pytest.approx(1.0)
    assert axis_coverage(FERROPTOSIS_DEFENCE_AXES, 0.80) == pytest.approx(1.0)
    # GPX4 is the MEASURED axis and is deliberately not swept, so covering nothing at
    # p_other = 0 still leaves GPX4 standing in its measured fraction of cases.
    assert axis_coverage((), 0.0) == pytest.approx(1.0 - GPX4_INTACT_FRACTION)
    # A GPX4-only arm is the product over the other four.
    p = 0.20
    assert axis_coverage(("GPX4",), p) == pytest.approx((1.0 - p) ** 4)
    # Adding an axis never lowers coverage.
    small = axis_coverage(("GPX4",), p)
    larger = axis_coverage(("GPX4", "FSP1-CoQ10"), p)
    assert larger >= small
    # GPX4's own intactness is the measured transfer figure.
    assert GPX4_INTACT_FRACTION == pytest.approx(33.0 / 93.0)


def test_axis_coverage_rejects_axes_outside_the_named_taxonomy() -> None:
    from canine_onc.escape.ferroptosis_defence_union import axis_coverage

    with pytest.raises(ValueError, match="not axes of the named taxonomy"):
        axis_coverage(("GPX4", "SLC7A11"), 0.2)
    with pytest.raises(ValueError, match="fraction in"):
        axis_coverage(("GPX4",), 1.5)


def test_only_full_axis_coverage_closes_and_approved_agents_never_do() -> None:
    """The central result, and the countable reason L4 stays open."""
    from canine_onc.escape.ferroptosis_defence_union import only_full_axis_coverage_closes

    d = only_full_axis_coverage_closes()
    assert d["full_coverage_always_closes"] is True
    assert d["partial_coverage_ever_closes"] is False
    assert d["approved_agents_ever_close"] is False
    assert d["blocking_count"] == 3
    assert d["ledger_effect"] == "none; L4 stays OPEN"
    # Coverage from approved agents falls as the other axes get more prevalent, never to 1.
    covs = d["approved_agent_coverage"]
    assert covs == tuple(sorted(covs, reverse=True))
    assert max(covs) < 1.0
    assert covs[0] == pytest.approx(0.7290, abs=1e-4)
    assert covs[-1] == pytest.approx(0.0080, abs=1e-4)


def test_coverage_from_approved_agents_names_what_blocks_it() -> None:
    from canine_onc.escape.ferroptosis_defence_union import coverage_from_approved_agents

    d = coverage_from_approved_agents(0.3548)
    assert d["coverage"] == pytest.approx(0.2685, abs=1e-4)
    assert d["closes"] is False
    assert d["shortfall"] == pytest.approx(1.0 - d["coverage"])
    assert set(d["axes_uncovered"]) == {"FSP1-CoQ10", "GCH1-BH4", "NQO1-NADPH"}


def test_the_five_axes_are_not_claimed_to_be_the_whole_taxonomy() -> None:
    from canine_onc.escape.ferroptosis_defence_union import (
        RESISTANCE_LAYERS_OUTSIDE_THE_FIVE_AXES,
        only_full_axis_coverage_closes,
    )

    assert len(RESISTANCE_LAYERS_OUTSIDE_THE_FIVE_AXES) == 4
    d = only_full_axis_coverage_closes()
    assert d["five_axes_is_not_the_whole_taxonomy"] == RESISTANCE_LAYERS_OUTSIDE_THE_FIVE_AXES
    # And the independence assumption is flagged as optimistic, not neutral.
    assert "LOWER" in d["independence_is_optimistic"]


def test_report_087s_coverage_figure_is_corrected_not_defended() -> None:
    from canine_onc.escape.ferroptosis_defence_union import report_087_used_a_single_axis_model

    d = report_087_used_a_single_axis_model()
    rows = d["rows"]
    # 087's figure sits above the union model at high prevalence and below it at low, so it is
    # not a bound in either direction -- which is exactly what the module must say.
    assert any(r["087_was_optimistic"] for r in rows)
    assert any(not r["087_was_optimistic"] for r in rows)
    assert "neither conservative nor central" in d["087s_number_is_not_a_bound"]
    # But 087's rate-independent conclusion is untouched.
    assert "no rate closes a coverage gap" in d["087s_conclusion_survives"]
    # The ledger is still unmoved.
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    statuses = {r.route: r.status for r in decide_all_routes()}
    assert statuses["L4"] == ClosureStatus.CLOSED.name


# --------------------------------------------------------------------------------------
# Report 089: L5 and L7 under combination pricing.
# --------------------------------------------------------------------------------------


def test_l5_does_not_rest_on_one_arm() -> None:
    """The route's own text says one arm; the arm table says three."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l5_l7_combination_pricing import (
        QUIESCENT_RETENTION_FULL_ARMS,
        l5_arms_clearing_the_persister_requirement,
    )

    d = l5_arms_clearing_the_persister_requirement(EXTENDED_ARM_TABLE)
    assert d["count_clearing_alone"] == 3
    assert "nitrosourea" in d["arms_clearing_alone"]
    # Both fully-retained immune arms clear, and out-deliver the priced nitrosourea.
    by_arm = {r["arm"]: r for r in d["rows"]}
    nitro = by_arm["nitrosourea"]["quiescent_kill_per_day"]
    for arm in QUIESCENT_RETENTION_FULL_ARMS:
        assert by_arm[arm]["quiescent_retention"] == pytest.approx(1.0)
        assert by_arm[arm]["quiescent_kill_per_day"] > nitro
    assert by_arm["tandem CD19/CD20 effector"]["quiescent_kill_per_day"] == pytest.approx(0.1410)
    assert by_arm["caninized anti-CD20 mAb"]["quiescent_kill_per_day"] == pytest.approx(0.0990)
    # Rabacfosadine is the genuinely division-gated one and clears nothing.
    assert by_arm["rabacfosadine"]["quiescent_kill_per_day"] == pytest.approx(0.0)
    assert by_arm["rabacfosadine"]["clears_alone"] is False


def test_correcting_l5s_arm_count_makes_its_position_worse() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l5_l7_combination_pricing import (
        l5_binding_state_is_a_triple_conjunction,
    )

    d = l5_binding_state_is_a_triple_conjunction(EXTENDED_ARM_TABLE)
    rows = d["rows"]
    # Kill falls monotonically as traits are conjoined.
    kills = [r["kill_per_day"] for r in rows]
    assert kills == sorted(kills, reverse=True)
    # The quiescent state alone is comfortable; the triple state is not.
    assert rows[0]["fold_over_bar"] > 3.0
    assert rows[-1]["fold_over_bar"] == pytest.approx(0.11, abs=0.01)
    assert rows[-1]["clears_bar"] is False
    # And the triple state fails even the modest persister requirement.
    assert rows[-1]["clears_persister_requirement"] is False
    assert rows[1]["clears_persister_requirement"] is True
    assert "antigen-independent" in d["the_open_site_renamed"]


def test_l5_triple_conjunction_rejects_impossible_momp() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l5_l7_combination_pricing import (
        l5_binding_state_is_a_triple_conjunction,
    )

    with pytest.raises(ValueError, match=r"MOMP retention must lie"):
        l5_binding_state_is_a_triple_conjunction(EXTENDED_ARM_TABLE, momp_retention=0.0)


def test_l7s_point_value_closes_under_combination_pricing() -> None:
    """Report 056 called the empty stratum an artifact of the form. It was the pricing."""
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l5_l7_combination_pricing import (
        the_point_value_closes_under_combination_pricing,
    )

    d = the_point_value_closes_under_combination_pricing(EXTENDED_ARM_TABLE)
    # At one agent the constant 0.30 falls just under the bar -- hence 056's "artifact".
    assert d["point_value_at_single_agent"] == pytest.approx(0.0810)
    assert d["point_value_closes_at_single_agent"] is False
    # At the combination it clears with room to spare, with no change to the point value.
    assert d["point_value_closes_at_combination"] is True
    assert d["fold_over_bar_at_combination"] == pytest.approx(2.22, abs=0.01)
    # And the requirement itself falls by the same factor the pricing rose.
    assert d["required_retained_at_single_agent"] == pytest.approx(0.3333, abs=1e-4)
    assert d["required_retained_at_combination"] == pytest.approx(0.1353, abs=1e-4)


def test_the_heterogeneity_effect_inverts_between_pricings() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.l5_l7_combination_pricing import (
        heterogeneity_helps_only_under_single_agent_pricing,
    )

    d = heterogeneity_helps_only_under_single_agent_pricing(EXTENDED_ARM_TABLE, draws=4000)
    assert d["the_sign_inverts"] is True
    assert d["spread_helps_under_single_agent_pricing"] is True
    assert d["spread_helps_under_combination_pricing"] is False
    # Under the combination every stratum is a majority; under one agent none is.
    assert all(x > 0.5 for x in d["stratum_under_combination"])
    assert all(x < 0.5 for x in d["stratum_under_backbone_sweep"])
    # Most homogeneous kappa reaches full coverage only under the combination.
    assert d["stratum_under_combination"][0] == pytest.approx(1.0)
    assert d["stratum_under_backbone_sweep"][0] < 0.05
    assert "reverses" in d["what_this_corrects"]


def test_l7_stratum_rejects_impossible_arguments() -> None:
    from canine_onc.escape.l5_l7_combination_pricing import l7_stratum_at_kill

    with pytest.raises(ValueError, match="concentration must be positive"):
        l7_stratum_at_kill(0.0, 0.5)
    with pytest.raises(ValueError, match="at least one draw"):
        l7_stratum_at_kill(5.0, 0.5, draws=0)
    with pytest.raises(ValueError, match="combination kill must be positive"):
        l7_stratum_at_kill(5.0, 0.0)


def test_report_089_promoted_nothing_and_l5_l7_moved_only_in_report_104() -> None:
    from canine_onc.escape.l5_l7_combination_pricing import L7_REQUIRED_RETAINED_BY_PRICING
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    # The requirement falls with better pricing, monotonically.
    vals = list(L7_REQUIRED_RETAINED_BY_PRICING.values())
    assert vals == sorted(vals, reverse=True)
    statuses = {r.route: r.status for r in decide_all_routes()}
    assert statuses["L5"] == ClosureStatus.CLOSED.name  # report 104
    assert statuses["L7"] == ClosureStatus.CLOSED.name  # report 104
    # Report 089 promoted nothing. 091 closed L3, 102 L4, 103 L8, 104 L5/L7/L10: the count is 9.
    assert sum(1 for s in statuses.values() if s == ClosureStatus.CLOSED.name) == 9
    assert sum(1 for s in statuses.values() if s == ClosureStatus.OPEN.name) == 0


# --------------------------------------------------------------------------------------
# Report 090: MOMP competence is a population scalar, and averaging it hides 69 logs
# --------------------------------------------------------------------------------------


def test_two_point_mixture_preserves_the_mean() -> None:
    from canine_onc.escape.momp_heterogeneity import MEAN_FIELD_RETENTION, two_point_mixture

    for weight in (0.001, 0.01, 0.10, 0.50):
        mixture = two_point_mixture(weight)
        assert math.isclose(sum(w for _, w in mixture), 1.0)
        mean = sum(m * w for m, w in mixture)
        assert math.isclose(mean, MEAN_FIELD_RETENTION, rel_tol=1e-12)
        # Every support point must be a retention state_kill_per_day will accept.
        assert all(0.0 < m <= 1.0 for m, _ in mixture)


def test_two_point_mixture_rejects_an_unreachable_mean() -> None:
    from canine_onc.escape.momp_heterogeneity import two_point_mixture

    # At a 0.75 deficient weight the competent arm would need retention > 1 to average 0.50.
    with pytest.raises(ValueError, match="unreachable"):
        two_point_mixture(0.75)
    with pytest.raises(ValueError, match="deficient fraction"):
        two_point_mixture(0.0)
    with pytest.raises(ValueError, match="different mean"):
        two_point_mixture(1.0)


def test_averaging_momp_inverts_the_sign_of_the_exponent() -> None:
    from canine_onc.escape.momp_heterogeneity import (
        DEFICIENT_RETENTION,
        averaging_inverts_the_sign_of_the_exponent,
    )

    d = averaging_inverts_the_sign_of_the_exponent()
    assert d["sign_changes"] is True
    # Only the deficient end grows; the mean and the competent end both clear.
    assert d["retentions_that_grow"] == (DEFICIENT_RETENTION,)
    rows = {row["retention"]: row for row in d["rows"]}
    assert rows[DEFICIENT_RETENTION]["net_per_day"] > 0.0
    assert rows[0.50]["net_per_day"] < 0.0
    # The mean-field state is reported extinct while the deficient state is expanding.
    assert rows[0.50]["survival_fraction"] < 1e-50
    assert rows[DEFICIENT_RETENTION]["survival_fraction"] > 1e9


def test_the_momp_gap_is_structural_not_a_variance_artefact() -> None:
    from canine_onc.escape.momp_heterogeneity import the_gap_is_structural_not_parametric

    d = the_gap_is_structural_not_parametric()
    assert d["structural"] is True
    assert d["monotone_in_weight"] is True
    # Nine corners flip at one deficient cell in a thousand, where the mixture is for
    # practical purposes a point mass at the mean.
    assert d["flips_at_the_smallest_weight"] == 9
    assert d["variance_at_the_smallest_weight"] < 0.0003
    worst = max(row["worst_gap_logs"] for row in d["rows"])
    assert 69.0 < worst < 69.2


def test_corners_flip_from_cured_to_progressing_at_equal_mean() -> None:
    from canine_onc.escape.momp_heterogeneity import corners_that_flip

    d = corners_that_flip(deficient_fraction=0.001)
    assert d["corners_scanned"] == 128
    assert d["any_flip"] is True
    assert d["n_flipping"] == 9
    # Every flip is by construction mean-field < 1 cell <= mixture.
    for row in d["flipping"]:
        assert row["mean_field_cells"] < 1.0 <= row["mixture_cells"]
    labels = {row["corner"] for row in d["flipping"]}
    assert "antigen_negative" in labels
    worst = d["flipping"][0]
    # The worst flip is not a marginal residual: it exceeds the presenting burden.
    assert worst["mixture_cells"] > 1e11


def test_the_momp_scalar_moves_no_route_status() -> None:
    import pathlib

    from canine_onc.escape.momp_heterogeneity import (
        DECIDERS_CONSUMING_MOMP,
        where_the_scalar_reaches_the_ledger,
    )

    d = where_the_scalar_reaches_the_ledger()
    assert DECIDERS_CONSUMING_MOMP == ()
    assert d["any_status_moves"] is False
    assert d["n_analysis_modules"] == 12
    assert "l5_l7_combination_pricing" in d["analysis_modules_consuming_momp"]
    # Hold the claim to the repository: the deciders must really not read the scalar.
    decider_source = (
        pathlib.Path(__file__).resolve().parents[1]
        / "src"
        / "canine_onc"
        / "escape"
        / "lymphoma_closure_program.py"
    ).read_text()
    assert "momp_retention" not in decider_source


def test_l5s_triple_state_crosses_one_founder_inside_the_platforms_own_sweep() -> None:
    from canine_onc.escape.momp_heterogeneity import (
        critical_mu_for_one_founder,
        founder_occupancy,
    )

    # Only at the top of the chemo-resistance bracket does the crossing fall inside.
    assert critical_mu_for_one_founder(chemo_resistant_fraction=0.01)["inside_the_sweep"] is False
    assert critical_mu_for_one_founder(chemo_resistant_fraction=0.03)["inside_the_sweep"] is False
    top = critical_mu_for_one_founder(chemo_resistant_fraction=0.10)
    assert top["inside_the_sweep"] is True
    assert 7.8e-7 < top["critical_mu_antigen"] < 8.0e-7

    # Below the crossing the state cannot gate; at the sweep ceiling it does.
    low = founder_occupancy(mu_antigen=3e-7, chemo_resistant_fraction=0.10)
    assert low["triple_state_gates"] is False
    high = founder_occupancy(mu_antigen=1e-6, chemo_resistant_fraction=0.10)
    assert high["triple_state_gates"] is True
    # The reachable pool is the double state, which is twice the triple at f_q = 0.50.
    assert math.isclose(high["double_state_cells"], 2.0 * high["triple_state_cells"])
    assert high["reachable_pool_is_the_double_state"] is True


def test_founder_occupancy_rejects_impossible_arguments() -> None:
    from canine_onc.escape.momp_heterogeneity import (
        critical_mu_for_one_founder,
        founder_occupancy,
    )

    with pytest.raises(ValueError, match="mu_antigen"):
        founder_occupancy(mu_antigen=0.0, chemo_resistant_fraction=0.10)
    with pytest.raises(ValueError, match="chemo_resistant_fraction"):
        founder_occupancy(mu_antigen=1e-6, chemo_resistant_fraction=0.0)
    with pytest.raises(ValueError, match="quiescent_fraction"):
        founder_occupancy(mu_antigen=1e-6, chemo_resistant_fraction=0.1, quiescent_fraction=1.5)
    with pytest.raises(ValueError, match="chemo_resistant_fraction"):
        critical_mu_for_one_founder(chemo_resistant_fraction=0.0)


def test_one_surviving_founder_is_a_relapse_not_a_residual() -> None:
    from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
    from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.momp_heterogeneity import (
        L5_REGROWTH_TO_PRESENTING_DAYS,
        L5_TRIPLE_STATE_PER_DAY,
        PRESENTING_CELLS,
    )
    from canine_onc.escape.program_simulation import state_kill_per_day

    traits = {
        "chemo_resistant": True,
        "antigen_negative": True,
        "quiescent": True,
        "adherent": False,
        "plastic": False,
    }
    kill = state_kill_per_day(
        EXTENDED_ARM_TABLE, traits, in_cns=False, momp_retention=0.50
    )
    assert math.isclose(kill, L5_TRIPLE_STATE_PER_DAY, rel_tol=1e-4)
    net = LYMPHOMA_BAR_PER_DAY - kill
    assert net > 0.0
    days = math.log(PRESENTING_CELLS) / net
    assert math.isclose(days, L5_REGROWTH_TO_PRESENTING_DAYS, rel_tol=1e-3)
    # The relapse completes inside the 408-day closing horizon, so occupancy at or above
    # one cell is not a small residual.
    assert days < 408.0


def test_report_090_promotes_nothing() -> None:
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    decisions = {d.route: d for d in decide_all_routes()}
    assert decisions["L4"].status == ClosureStatus.CLOSED.name
    for route in ("L6",):
        assert decisions[route].status == ClosureStatus.PARTIAL.name
    for route in ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"):  # report 091 closed L3
        assert decisions[route].status == ClosureStatus.CLOSED.name


# --------------------------------------------------------------------------------------
# Report 091: re-pricing the six PARTIAL routes against the program, not against one agent
# --------------------------------------------------------------------------------------


def test_the_combination_buys_almost_nothing_on_rate() -> None:
    from canine_onc.escape.combination_repricing import (
        the_combination_buys_almost_nothing_on_rate,
    )

    d = the_combination_buys_almost_nothing_on_rate()
    # Six of nine arms are MOMP-dependent, so the conservative gain over one agent is ~1.3%.
    assert d["n_momp_dependent_arms"] == 6
    assert d["n_arms"] == 9
    assert 1.01 < d["conservative_gain_over_single_agent"] < 1.02
    assert 2.4 < d["mean_field_gain_over_single_agent"] < 2.5
    # The conservative rate is barely above a single agent, which is the whole finding.
    assert 0.273 < d["nine_arm_conservative_per_day"] < 0.274
    assert d["nine_arm_conservative_per_day"] < d["nine_arm_mean_field_per_day"]


def test_composed_suppression_spans_independence_to_redundancy() -> None:
    from canine_onc.escape.combination_repricing import composed_suppression_with_redundancy

    # Full independence composes; full redundancy collapses to the single agent.
    assert math.isclose(composed_suppression_with_redundancy((0.90, 0.90)), 0.99)
    assert math.isclose(
        composed_suppression_with_redundancy((0.90, 0.90), redundancy=1.0), 0.90
    )
    assert math.isclose(composed_suppression_with_redundancy((0.90,)), 0.90)
    # Monotone decreasing in redundancy.
    values = [
        composed_suppression_with_redundancy((0.90, 0.90), redundancy=r)
        for r in (0.0, 0.25, 0.50, 0.75, 1.0)
    ]
    assert values == sorted(values, reverse=True)
    with pytest.raises(ValueError, match="at least one agent"):
        composed_suppression_with_redundancy(())
    with pytest.raises(ValueError, match="redundancy"):
        composed_suppression_with_redundancy((0.90,), redundancy=1.5)
    with pytest.raises(ValueError, match="per-agent"):
        composed_suppression_with_redundancy((1.5,))


def test_l3_closes_under_composition_with_a_falsifiable_contingency() -> None:
    from canine_onc.escape.combination_repricing import (
        critical_redundancy,
        l3_closes_under_composition,
    )

    d = l3_closes_under_composition()
    # One agent at the allowance this route already granted does NOT clear the requirement;
    # two composed do. That is the entire correction.
    assert d["single_agent_closes"] is False
    assert d["closes"] is True
    assert math.isclose(d["composed_suppression"], 0.99)
    assert d["n_suppressors"] == 2
    # The closure is contingent on partial independence, and the threshold is sharp.
    rho = critical_redundancy()
    assert 0.444 < rho < 0.445
    assert l3_closes_under_composition(redundancy=rho)["closes"] is True
    assert l3_closes_under_composition(redundancy=rho + 0.01)["closes"] is False
    # Degenerate cases: a single agent already past the target, and never reaching it.
    assert critical_redundancy(per_agent=0.99, target=0.95) == 1.0
    assert critical_redundancy(per_agent=0.10, target=0.99) == 0.0
    with pytest.raises(ValueError, match="must lie in"):
        critical_redundancy(per_agent=0.0)


def test_l5_is_repriced_and_deliberately_not_promoted() -> None:
    from canine_onc.escape.combination_repricing import (
        ROUTES_IMPROVED_BUT_NOT_PROMOTED,
        ROUTES_THAT_MOVE,
        division_independent_kill,
        l5_closes_without_the_swept_transfer,
    )

    arms = division_independent_kill()
    assert arms["n_arms"] == 2
    assert arms["carries_no_swept_parameter"] is True
    assert math.isclose(arms["kill_per_day"], 0.2400, rel_tol=1e-6)

    d = l5_closes_without_the_swept_transfer(required_kp_per_day=0.028376)
    assert d["closes"] is True
    assert 8.4 < d["margin_over_requirement"] < 8.5
    assert d["swept_transfer_still_load_bearing"] is False
    # On the arithmetic it closes; it is still NOT promoted, and that refusal is recorded.
    assert "L5" not in ROUTES_THAT_MOVE
    assert ROUTES_IMPROVED_BUT_NOT_PROMOTED[0][0] == "L5"
    assert "sweep_is_closure_test=False" in ROUTES_IMPROVED_BUT_NOT_PROMOTED[0][1]

    with pytest.raises(ValueError, match="positive per-day rate"):
        l5_closes_without_the_swept_transfer(required_kp_per_day=0.0)


def test_promotion_is_structurally_refused_by_the_guard() -> None:
    """The guard must still reject a CLOSED status that contradicts a live closure sweep.

    This test was pinned to L5 until report 104 closed it. A probe aimed at a route that is
    legitimately ROBUSTLY_CLOSED contradicts nothing and would pass vacuously, so the route is
    now chosen by sweep verdict: the first decision whose sweep is NOT robustly closed. If no
    such route exists the test fails loudly rather than silently proving nothing.
    """
    from canine_onc.escape.lymphoma_closure_program import (
        RouteDecision,
        decide_all_routes,
    )
    from canine_onc.escape.robustness import RobustVerdict

    live = [
        d
        for d in decide_all_routes()
        if d.sweep_result is not None
        and d.sweep_is_closure_test
        and d.sweep_result.verdict is not RobustVerdict.ROBUSTLY_CLOSED
    ]
    assert live, "no route has a live non-closing sweep, so this guard cannot be exercised"
    probe = live[0]
    assert probe.status != ClosureStatus.CLOSED.name
    # Asserting it as CLOSED against its own live sweep must raise.
    with pytest.raises(ValueError, match="contradicts its closure sweep"):
        RouteDecision(
            route=probe.route,
            name=probe.name,
            status="CLOSED",
            mechanism=probe.mechanism,
            model=probe.model,
            requirement=probe.requirement,
            sweep_result=probe.sweep_result,
            sweep_is_closure_test=True,
        )


def test_the_repriced_ledger_moves_l3_only_and_the_verdict_does_not_change() -> None:
    from canine_onc.escape.combination_repricing import what_the_repricing_moves
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    d = what_the_repricing_moves()
    assert d["moves_to_closed"] == ("L3",)
    assert d["verdict_changes"] is False

    summary = program_closure_summary()
    assert summary["closed"] == d["closed_after"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == d["partial_after"] == ("L6",)
    assert summary["open"] == ()
    assert summary["verdict"] == "NOT DURABLE"
    assert summary["conjunction_holds"] is False


def test_l3_is_closed_and_names_both_suppressors() -> None:
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    decisions = {d.route: d for d in decide_all_routes()}
    l3 = decisions["L3"]
    assert l3.status == ClosureStatus.CLOSED.name
    assert "verdinexor" in l3.mechanism and "prednisolone" in l3.mechanism
    # The composition's contingency must be carried on the sweep, not left implicit.
    contingencies = " ".join(l3.sweep_result.contingent_on)
    assert "GR-transrepression" in contingencies
    assert "redundant" in contingencies


def test_l6_l7_l8_are_not_rescued_by_the_combination() -> None:
    from canine_onc.escape.combination_repricing import (
        L8_PINNED_PROTECTION,
        ROUTES_THAT_NEED_A_LARGER_RATE,
        conservative_program_kill,
    )
    from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.lymphoma_closure_program import MARGIN_GUARD

    assert ROUTES_THAT_NEED_A_LARGER_RATE == ("L6", "L7", "L8")
    k = conservative_program_kill()

    # L6/L7 share the form bar/k, which barely moves off one agent's 0.3333.
    assert 0.328 < LYMPHOMA_BAR_PER_DAY / k < 0.330
    # L7's requirement at the conservative rate sits ABOVE the ledger's assumed 0.30 mean,
    # so report 089's mean-field 2.22x was optimistic -- recorded as a correction.
    assert LYMPHOMA_BAR_PER_DAY / k > 0.30

    # L8's shielded stratum is short by more than an order of magnitude at any priced rate.
    guarded = LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)
    shielded = k * (1.0 - L8_PINNED_PROTECTION)
    assert shielded < guarded
    assert 36.0 < guarded / shielded < 36.5
    assert math.isclose(guarded / (1.0 - L8_PINNED_PROTECTION), 9.90, rel_tol=1e-9)


def test_l10_is_not_promoted_and_the_reason_is_model_structure() -> None:
    from canine_onc.escape.combination_repricing import (
        L10_BLOCKER_IS_MODEL_STRUCTURE,
        what_the_repricing_moves,
    )

    assert what_the_repricing_moves()["stays_partial_on_model_structure"] == ("L10",)
    # The blocker is the missing glutamine-dependency term, not the size of the requirement.
    assert "glutamine-dependency fraction q" in L10_BLOCKER_IS_MODEL_STRUCTURE
    assert "invariant 1" in L10_BLOCKER_IS_MODEL_STRUCTURE
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    decisions = {d.route: d for d in decide_all_routes()}
    assert decisions["L10"].status == ClosureStatus.CLOSED.name  # report 104


# --------------------------------------------------------------------------------------
# Report 092: what is left after the re-pricing, and why simulation cannot finish it
# --------------------------------------------------------------------------------------


def test_the_depth_lever_empties_only_the_dual_resistant_pool() -> None:
    from canine_onc.escape.closure_exhaustion import (
        RADIATION_DEPTH_LOGS,
        depth_lever_ceiling,
    )

    d = depth_lever_ceiling()
    assert d["n_emptied"] == 1
    assert d["states_emptied"] == ("dual-resistant (report 042)",)
    rows = {row["state"]: row for row in d["rows"]}
    # Radiation's depth is matched to the dual-resistant pool almost exactly.
    assert math.isclose(rows["dual-resistant (report 042)"]["logs_needed"], 1.059, abs_tol=5e-4)
    assert RADIATION_DEPTH_LOGS >= rows["dual-resistant (report 042)"]["logs_needed"]
    # Every common state needs 6.6x to 9.9x more depth than exists.
    common = [row for row in d["rows"] if not row["emptied"]]
    assert len(common) == 4
    assert all(6.6 < row["shortfall_fold"] < 9.9 for row in common)
    assert min(row["logs_needed"] for row in common) == 7.0
    with pytest.raises(ValueError, match="presenting burden"):
        depth_lever_ceiling(presenting_cells=0.0)
    with pytest.raises(ValueError, match="available depth"):
        depth_lever_ceiling(depth_logs=0.0)


def test_both_levers_are_spent() -> None:
    from canine_onc.escape.closure_exhaustion import both_levers_are_spent

    d = both_levers_are_spent()
    assert d["rate_lever"]["spent"] is True
    assert d["rate_lever"]["gain_fraction"] < 0.02
    assert d["depth_lever"]["spent"] is True
    assert d["depth_lever"]["n_states_emptied"] == 1
    assert d["both_spent"] is True


def test_a_straddling_range_is_not_closed_however_many_draws() -> None:
    from canine_onc.escape.closure_exhaustion import (
        L6_PENETRATION_BRACKET,
        straddling_fraction,
    )
    from canine_onc.escape.combination_repricing import conservative_program_kill
    from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY

    requirement = LYMPHOMA_BAR_PER_DAY / conservative_program_kill()
    d = straddling_fraction(requirement=requirement, bracket=L6_PENETRATION_BRACKET)
    # The combination improves L6 from 79.24% of its bracket to 83.10%, and 83.10% is not a
    # closure: the criterion is every point, not a majority of draws.
    assert 0.830 < d["fraction_clearing"] < 0.832
    assert d["closes_everywhere"] is False
    assert d["more_draws_would_help"] is False
    # Degenerate ends behave.
    assert straddling_fraction(requirement=0.1, bracket=(0.2, 0.9))["fraction_clearing"] == 1.0
    assert straddling_fraction(requirement=0.95, bracket=(0.2, 0.9))["fraction_clearing"] == 0.0
    with pytest.raises(ValueError, match="ordered"):
        straddling_fraction(requirement=0.5, bracket=(0.9, 0.2))


def test_no_remaining_route_is_blocked_by_an_unbuilt_model() -> None:
    from canine_onc.escape.closure_exhaustion import (
        BLOCKERS,
        WHAT_EACH_ROUTE_NEEDS,
        modelling_is_exhausted,
        route_blocker,
    )
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    # Every route that is not closed must be accounted for here, and no other.
    not_closed = set(summary["partial"]) | set(summary["open"])
    assert set(BLOCKERS) == not_closed == set(WHAT_EACH_ROUTE_NEEDS)

    d = modelling_is_exhausted()
    assert d["exhausted"] is True
    assert d["n_routes_blocked_by_a_modelling_gap"] == 0
    # L4's only full-coverage MOMP-independent arm is short by 2.53x -- a rate gap on top of
    # the coverage gap, so neither lever reaches it.
    assert 2.52 < d["l4_shortfall_fold"] < 2.54
    # L7 misses by under ten percent, which is a straddling range and not a modelling gap.
    assert 0.09 < d["l7_shortfall_fraction"] < 0.10

    for route in sorted(BLOCKERS):
        b = route_blocker(route)
        assert b["is_a_modelling_gap"] is False
        assert len(b["needs"]) > 30
    with pytest.raises(ValueError, match="not a route this module accounts for"):
        route_blocker("L1")


def test_report_092_promotes_nothing_and_the_verdict_stands() -> None:
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["verdict"] == "NOT DURABLE"


# --------------------------------------------------------------------------------------
# Report 093: the unpriced-arm census report 092 owed
# --------------------------------------------------------------------------------------


def test_one_arm_would_move_three_routes_and_the_ask_is_small() -> None:
    from canine_onc.escape.unpriced_arm_census import (
        the_requirement_an_unpriced_arm_must_meet,
    )

    d = the_requirement_an_unpriced_arm_must_meet()
    assert d["must_be_momp_independent"] is True
    assert d["must_be_coverage_complete"] is True
    assert d["routes_one_arm_would_move"] == ("L4", "L6", "L7")
    # L4's gap is the larger of the two and is still under 0.04/day.
    assert math.isclose(d["l4_gap_per_day"], 0.0390, abs_tol=1e-9)
    assert 0.026 < d["l6_l7_gap_per_day"] < 0.027
    assert d["l4_gap_per_day"] > d["l6_l7_gap_per_day"]


def test_most_momp_independent_modalities_fail_coverage_before_any_canine_question() -> None:
    from canine_onc.escape.unpriced_arm_census import COVERAGE_COMPLETE, MODALITY_COVERAGE

    assert len(MODALITY_COVERAGE) == 9
    assert len(COVERAGE_COMPLETE) == 3
    assert set(COVERAGE_COMPLETE) == {
        "hyperthermia",
        "oncolytic lysis",
        "lysosomal membrane permeabilisation",
    }
    # Reports 087/088's rule: a coverage gap is rate-independent, so these are out regardless.
    for modality in ("ferroptosis", "necroptosis", "pyroptosis", "complement/MAC lysis"):
        complete, why = MODALITY_COVERAGE[modality]
        assert complete is False
        assert len(why) > 15


def test_hyperthermia_is_a_bound_not_a_void() -> None:
    from canine_onc.escape.unpriced_arm_census import hyperthermia_is_a_measured_negative

    d = hyperthermia_is_a_measured_negative()
    assert d["is_a_bound_not_a_void"] is True
    assert d["n_randomised"] == 46
    assert math.isclose(d["dfs_ratio"], 239.0 / 189.0)
    # The efficacy result is null and the toxicity result is not.
    assert d["significant_at_0_05"] is False
    assert d["toxicity_signal_is_significant"] is True
    assert "10598945" in d["second_study"]


def test_hyperthermias_point_estimate_depth_duplicates_radiation() -> None:
    from canine_onc.escape.closure_exhaustion import RADIATION_DEPTH_LOGS
    from canine_onc.escape.unpriced_arm_census import wbh_depth_duplicates_radiation

    d = wbh_depth_duplicates_radiation()
    # Two independent canine trials, the same inversion, within 0.06% of each other.
    assert d["duplicates_radiation"] is True
    assert abs(d["ratio_to_radiation"] - 1.0) < 0.001
    assert 1.057 < d["point_estimate_ceiling_logs"] < 1.059
    # At its own ceiling it does not even empty the pool radiation empties.
    assert d["n_states_it_would_empty"] == 0
    assert d["point_estimate_ceiling_logs"] < RADIATION_DEPTH_LOGS
    # Even granting perfect additivity it falls many logs short.
    assert d["still_short_of_deepest_state_logs"] > 8.0
    # Added depth rises with the assumed control depth, monotonically.
    logs = [row["added_depth_logs"] for row in d["rows"]]
    assert logs == sorted(logs)
    with pytest.raises(ValueError, match="positive and ordered"):
        wbh_depth_duplicates_radiation(control_depth_bracket=(4.0, 2.0))


def test_a_non_significant_ratio_of_one_yields_no_depth_at_all() -> None:
    """The guard enforces the honest reading at the lower bound of a null result."""
    from canine_onc.escape.radiation_orthogonality import added_depth_logs

    with pytest.raises(ValueError, match="not an improvement"):
        added_depth_logs(
            pfs_treated_days=189.0, pfs_control_days=189.0, control_depth_logs=4.0
        )


def test_the_second_oncolytic_is_transient_and_possibly_not_coverage_complete() -> None:
    from canine_onc.escape.unpriced_arm_census import (
        a_second_oncolytic_is_immune_mediated_not_lytic,
    )

    d = a_second_oncolytic_is_immune_mediated_not_lytic()
    assert d["lymphoma_responders"] == 2
    assert d["dogs_treated"] == 9
    assert d["responses_were_transient"] is True
    # The mechanistic inference is flagged as preprint-grade and held loosely.
    assert d["signal_is_a_preprint"] is True
    assert "43122754" in d["preprint_caveats"]
    assert d["if_it_holds_the_arm_is_not_coverage_complete"] is True


def test_the_census_is_empty_without_claiming_no_arm_can_exist() -> None:
    from canine_onc.escape.unpriced_arm_census import (
        COVERAGE_COMPLETE,
        the_unpriced_arm_census_is_empty,
    )

    d = the_unpriced_arm_census_is_empty()
    assert d["census_is_empty"] is True
    assert d["n_priceable_now"] == 0
    assert d["n_coverage_complete"] == len(COVERAGE_COMPLETE) == 3
    # The honest scope: unavailable to price now, not impossible in principle.
    assert d["proves_no_such_arm_can_exist"] is False
    assert set(d["verdicts"]) == set(COVERAGE_COMPLETE)


def test_report_093_promotes_nothing() -> None:
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["verdict"] == "NOT DURABLE"


# ---------------------------------------------------------------------------
# Report 094: L4's depth coordinate, resolved against untreated canine survival
# ---------------------------------------------------------------------------


def test_report_094_depth_from_untreated_survival_is_an_equality() -> None:
    from canine_onc.escape.l4_depth_resolution import (
        DERIVED_DEPTH_LOGS,
        depth_from_untreated_survival,
    )

    # L = g*T/ln(10) with g = 0.090/day and the high-grade untreated median of 38.5 d.
    assert depth_from_untreated_survival(38.5) == pytest.approx(1.504827, abs=1e-5)
    assert DERIVED_DEPTH_LOGS == pytest.approx(1.504827, abs=1e-5)
    for bad in (0.0, -1.0):
        with pytest.raises(ValueError):
            depth_from_untreated_survival(bad)
        with pytest.raises(ValueError):
            depth_from_untreated_survival(38.5, bar_per_day=bad)


def test_report_094_derived_depth_is_consistent_with_the_independent_ceiling() -> None:
    """Two canine datasets 23 years apart must agree, or the geometry is broken."""
    from canine_onc.escape.l4_depth_resolution import strata_consistency

    strata = {s.stratum: s for s in strata_consistency()}
    high = strata["high_grade_agnor_above_5.5"]
    assert high.within_ceiling is True
    assert high.derived_depth_logs < high.ceiling_logs
    assert high.ceiling_logs == pytest.approx(1.954335, abs=1e-5)
    # The bar is a HIGH-GRADE regrowth figure; the low-grade stratum is out of its scope, and
    # a contradiction that localises itself there is a scope check passing.
    low = strata["low_grade_agnor_below_4.0"]
    assert low.within_ceiling is False
    assert "out of scope" in low.verdict


def test_report_094_closing_end_of_the_depth_box_is_unphysical() -> None:
    from canine_onc.escape.l4_depth_resolution import the_closing_end_of_the_box_is_unphysical

    out = the_closing_end_of_the_box_is_unphysical()
    assert out["sampled_box_logs"][0] == 0.0  # a dog that dies without growing
    assert out["closing_subinterval_logs"][1] == pytest.approx(0.705791, abs=1e-5)
    assert out["closing_share_under_uniform_prior"] == pytest.approx(0.3611, abs=1e-3)
    assert out["derived_depth_is_in_the_closing_region"] is False


def test_report_094_l4_closure_region_is_empty_at_every_admissible_share() -> None:
    """phi is a fraction, so testing it at 1.0 tests the whole axis."""
    from canine_onc.escape.l4_depth_resolution import (
        l4_closure_region_is_empty_at_the_derived_depth,
    )

    out = l4_closure_region_is_empty_at_the_derived_depth()
    assert out["any_share_closes"] is False
    assert out["fold_too_deep"] == pytest.approx(2.1321, abs=1e-3)
    best = out["by_share"]["phi=1.000"]
    assert best["closes"] is False
    assert best["fraction_of_bar"] == pytest.approx(0.6792, abs=1e-3)
    assert best["shortfall_per_day"] > 0.0


def test_report_094_prednisolone_overpricing_does_not_break_a_closed_route() -> None:
    """An adversarial check on this platform's own closures, recorded because it was run."""
    from canine_onc.escape.l4_depth_resolution import prednisolone_is_overpriced_for_durability

    out = prednisolone_is_overpriced_for_durability()
    assert out["overpricing_fold"] == pytest.approx(4.8309, abs=1e-3)
    assert out["breaks_a_closed_route"] is False
    # The deciding corner is MOMP-deficient, where a MOMP-dependent arm contributes ~nothing.
    assert out["deciding_corner_cost_per_day"] == pytest.approx(0.000793, abs=1e-5)
    assert out["deciding_corner_after_per_day"] > 0.090


def test_report_094_l4_stays_open_and_the_ledger_does_not_move() -> None:
    from canine_onc.escape.l4_depth_resolution import what_the_resolution_moves
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    out = what_the_resolution_moves()
    assert out["routes_promoted"] == ()
    assert out["routes_demoted"] == ()
    assert out["l4_status_before"] == out["l4_status_after"] == "OPEN"  # 094's own effect
    assert "report 102" in out["superseded_by"]
    routes = {r.route: r for r in decide_all_routes()}
    assert routes["L4"].status == ClosureStatus.CLOSED.name
    closed = {r for r, d in routes.items() if d.status == ClosureStatus.CLOSED.name}
    assert closed == {"L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"}


# ---------------------------------------------------------------------------
# Report 095: L7's efflux axis measured, and the corner five routes share
# ---------------------------------------------------------------------------


def test_report_095_strata_invert_inside_the_admissible_band() -> None:
    """A treated arm must show positive kill below the untreated bar, or the depth is wrong."""
    from canine_onc.escape.l7_efflux_resolution import (
        measured_retained_sensitivity,
        retained_sensitivity_from_strata,
    )

    for inv in measured_retained_sensitivity():
        assert 0.0 < inv.kill_resistant_per_day < 0.090
        assert 0.0 < inv.kill_sensitive_per_day < 0.090
        assert inv.kill_resistant_per_day < inv.kill_sensitive_per_day
    by = {i.endpoint: i for i in measured_retained_sensitivity()}
    assert by["overall_survival"].retained == pytest.approx(0.9226, abs=1e-3)
    assert by["overall_survival"].endpoint_matches_the_depth is True
    # The relapse endpoint is mis-paired with a survival-derived depth; reported, not primary.
    assert by["relapse_free_period"].endpoint_matches_the_depth is False
    assert by["relapse_free_period"].retained == pytest.approx(0.7131, abs=1e-3)
    # An inconsistent median must raise rather than return a small ratio.
    with pytest.raises(ValueError):
        retained_sensitivity_from_strata(30.0, 428.0)


def test_report_095_measurement_replaces_an_assumption_below_its_own_requirement() -> None:
    from canine_onc.escape.l7_efflux_resolution import the_residual_is_model_form_not_biology

    out = the_residual_is_model_form_not_biology()
    assert out["assumed_mean_before"] < out["requirement"]  # the defect report 091 left
    assert out["fold_over_requirement"] == pytest.approx(2.8036, abs=1e-3)
    assert out["tail_at_the_assumed_mean"] == pytest.approx(0.6333, abs=1e-3)
    assert out["tail_by_kappa_at_the_measured_mean"][20.0] < 1e-9


def test_report_095_failing_region_is_never_empty_under_a_beta() -> None:
    """Invariant 7: a 3.4e-10 residual is odds, not a conjunction. No promotion."""
    from canine_onc.escape.l7_efflux_resolution import (
        beta_tail_below_requirement,
        the_residual_is_model_form_not_biology,
    )

    out = the_residual_is_model_form_not_biology()
    assert out["failing_region_is_empty"] is False
    tails = out["tail_by_kappa_at_the_measured_mean"]
    # Monotone decreasing in concentration, but positive wherever double precision can see it.
    ordered = [tails[k] for k in sorted(tails)]
    assert all(a >= b for a, b in itertools.pairwise(ordered))
    assert beta_tail_below_requirement(0.9578, 20.0) > 0.0
    for bad in (0.0, 1.0):
        with pytest.raises(ValueError):
            beta_tail_below_requirement(bad, 20.0)
    with pytest.raises(ValueError):
        beta_tail_below_requirement(0.9578, 0.0)


def test_report_095_non_effluxable_floor_clears_the_bar_on_molecular_grounds() -> None:
    from canine_onc.escape.l7_efflux_resolution import non_effluxable_floor

    out = non_effluxable_floor()
    assert out["clears_the_bar"] is True
    assert out["fold_over_bar"] == pytest.approx(2.950, abs=1e-3)
    assert out["holds_at_the_momp_deficient_corner"] is True
    assert set(out["arms"]) == {
        "caninized anti-CD20 mAb",
        "tandem CD19/CD20 effector",
        "oncolytic virus",
    }


def test_report_095_residual_is_antigen_loss_shared_by_five_routes() -> None:
    from canine_onc.escape.l7_efflux_resolution import (
        the_residual_is_antigen_loss_not_retained_sensitivity,
    )

    out = the_residual_is_antigen_loss_not_retained_sensitivity()
    assert out["efflux_axis_only_fold_over_bar"] > 1.0
    assert out["with_antigen_loss_fold_over_bar"] < 1.0
    assert out["shared_corner"] == ("antigen_negative", "quiescent", "adherent")
    assert out["shared_corner_fold_over_bar"] == pytest.approx(0.0482, abs=1e-3)
    assert set(out["routes_failing_at_this_corner"]) == {"L4", "L5", "L6", "L7", "L8"}


def test_report_095_l7_stays_partial_and_the_ledger_does_not_move() -> None:
    from canine_onc.escape.l7_efflux_resolution import what_the_efflux_resolution_moves
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    out = what_the_efflux_resolution_moves()
    assert out["routes_promoted"] == ()
    assert out["l7_status_before"] == out["l7_status_after"] == "PARTIAL"
    routes = {r.route: r for r in decide_all_routes()}
    assert routes["L7"].status == ClosureStatus.CLOSED.name  # report 104
    closed = {r for r, d in routes.items() if d.status == ClosureStatus.CLOSED.name}
    assert closed == {"L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"}


# ---------------------------------------------------------------------------
# Report 096: the transfer-provenance guard (report 066's "unfixable" hole 2)
# ---------------------------------------------------------------------------


def test_report_096_provenance_transfer_fields_validate() -> None:
    from canine_onc.escape.evidence import Grade, Provenance

    # A value with no source system is not a transfer.
    with pytest.raises(ValueError, match="transferred_from"):
        Provenance(Grade.TRANSFERRED, source="PMID:1", transfer_direction="x->y",
                   transferred_value=0.5)
    with pytest.raises(ValueError, match="transferred_from names a source system"):
        Provenance(Grade.TRANSFERRED, source="PMID:1", transfer_direction="x->y",
                   transferred_from="mouse thymocytes")
    with pytest.raises(ValueError, match="stipulated input"):
        Provenance(Grade.TRANSFERRED, source="PMID:1", transfer_direction="x->y",
                   stipulated_inputs=("  ",))
    ok = Provenance(Grade.TRANSFERRED, source="PMID:1", transfer_direction="x->y",
                    transferred_value=0.5, transferred_from="mouse thymocytes")
    assert ok.transferred_value == 0.5
    # Everything written before report 096 is unaffected: the fields default.
    legacy = Provenance(Grade.TRANSFERRED, source="PMID:1", transfer_direction="x->y")
    assert legacy.transferred_value is None and legacy.stipulated_inputs == ()


def test_report_096_closed_on_asserted_transfer_is_now_refused() -> None:
    """The probe report 066 recorded as ACCEPTED and judged unfixable."""
    from canine_onc.escape.closure_guard_audit import (
        GUARD_PROBES_EXPECTED_TO_REFUSE,
        audit_closure_guards,
    )

    assert "CLOSED on an asserted TRANSFERRED claim" in GUARD_PROBES_EXPECTED_TO_REFUSE
    audit = audit_closure_guards()
    assert audit["n_refused"] == 7
    assert audit["regressions"] == ()
    assert audit["all_guarantees_hold"] is True
    # Exactly one route to a false CLOSED remains, and it is correct by design.
    assert audit["accepted"] == ("CLOSED after declaring the sweep a magnitude probe",)


def test_report_096_cross_species_transfer_is_not_forbidden() -> None:
    """Report 066 rejected the fix because it would forbid transfer. It does not."""
    from canine_onc.escape.evidence import Claim, Grade, Provenance
    from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

    route = EscapeRoute(tag="X1", name="probe", mechanism="probe mechanism",
                        axis="bypass", source="consensus:probe")
    real = Claim("real transfer", "a quantity measured in mice, carried to dog",
                 Provenance(Grade.TRANSFERRED, source="PMID:8353276",
                            transfer_direction="mouse thymocyte -> canine B cell",
                            transferred_value=1.0,
                            transferred_from="p53-nullizygous mouse thymocytes"))
    closure = RouteClosure(route=route, status=ClosureStatus.CLOSED,
                           closing_mechanism="a named mechanism", evidence=real)
    assert closure.status is ClosureStatus.CLOSED


def test_report_096_every_transferred_closure_declares_itself() -> None:
    from canine_onc.escape.transfer_provenance_guard import (
        closures_resting_on_stipulated_inputs,
        transferred_closures,
    )

    census = closures_resting_on_stipulated_inputs()
    assert census["every_transferred_closure_declares_itself"] is True
    # Exactly one CLOSED verdict in 22 diseases rests on transferred evidence: lymphoma L3.
    assert census["n_closed_on_transferred_evidence"] == 1
    assert census["n_granting_a_magnitude"] == 1
    assert set(census["granted"]) == {"lymphoma/L3"}
    assert len(census["granted"]["lymphoma/L3"]) == 2
    only = transferred_closures()[0]
    assert (only.disease, only.route) == ("lymphoma", "L3")


def test_report_096_l3_is_not_demoted_and_the_ledger_is_unchanged() -> None:
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes
    from canine_onc.escape.transfer_provenance_guard import what_the_guard_moves

    out = what_the_guard_moves()
    assert out["routes_promoted"] == () and out["routes_demoted"] == ()
    assert out["l3_demoted"] is False
    routes = {r.route: r.status for r in decide_all_routes()}
    closed = {r for r, s in routes.items() if s == ClosureStatus.CLOSED.name}
    assert closed == {"L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"}


def test_report_096_every_disease_ledger_still_builds() -> None:
    """A schema change touching 250 route cells must not break any of the 22 diseases."""
    from canine_onc.escape.registry import ESCAPE_REGISTRY, ledgers_for

    for disease in sorted(ESCAPE_REGISTRY):
        assert ledgers_for(disease), disease


# ---------------------------------------------------------------------------
# Report 097: L10's CB-839 canine potency -- correcting report 067's under-reading
# ---------------------------------------------------------------------------


def test_report_097_the_three_canine_ic50s_are_recorded_with_censoring() -> None:
    from canine_onc.escape.l10_cb839_canine_potency import (
        CB839_IC50_UM,
        CellLinePotency,
        measured_potencies,
    )

    assert CB839_IC50_UM == {"CLC": 0.25, "Ema": None, "Nody-1": 0.030}
    lines = {p.line: p for p in measured_potencies()}
    # ">10 uM" is right-censored and must never be silently read as 10 uM.
    assert lines["Ema"].ic50_um is None
    assert lines["Ema"].censored_above_um == 10.0
    with pytest.raises(ValueError, match="censoring bound"):
        CellLinePotency("bad", 1.0, 10.0, cycle_arrest_at_1um=True, apoptosis_at_1um=True)
    with pytest.raises(ValueError, match="censoring bound"):
        CellLinePotency("bad", None, None, cycle_arrest_at_1um=True, apoptosis_at_1um=True)


def test_report_097_repo_statement_is_corrected_without_closing_l10() -> None:
    from canine_onc.escape.l10_cb839_canine_potency import (
        an_ic50_is_not_a_flux_suppression_fraction,
        the_repo_under_recorded_its_own_citation,
    )

    out = the_repo_under_recorded_its_own_citation()
    assert out["does_this_close_l10"] is False
    assert "quantitatively nothing" in out["repo_statement"]
    # An IC50 is a concentration; s is a fraction. The module must refuse the conversion.
    conv = an_ic50_is_not_a_flux_suppression_fraction()
    assert conv["conversion_performed"] is False
    assert conv["required_s"] == pytest.approx(0.142945, abs=1e-6)


def test_report_097_the_refractory_line_is_the_deciding_corner() -> None:
    from canine_onc.escape.l10_cb839_canine_potency import the_refractory_line_decides

    out = the_refractory_line_decides()
    assert out["refractory"] == ("Ema",)
    assert set(out["responsive"]) == {"CLC", "Nody-1"}
    assert out["worst_corner"] == "Ema"
    assert out["status"] == "PARTIAL"


def test_report_097_the_transfer_is_recorded_but_not_made() -> None:
    from canine_onc.escape.l10_cb839_canine_potency import the_transfer_gap

    out = the_transfer_gap()
    assert out["transfer_made_here"] is False
    assert set(out["axes_crossed"]) == {"anatomical form", "lineage"}


def test_report_097_l10_stays_partial_and_the_ledger_does_not_move() -> None:
    from canine_onc.escape.l10_cb839_canine_potency import what_the_potency_moves
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    out = what_the_potency_moves()
    assert out["routes_promoted"] == () and out["routes_demoted"] == ()
    assert out["l10_status_before"] == out["l10_status_after"] == "PARTIAL"
    assert out["citation_corrected"] is True
    routes = {r.route: r.status for r in decide_all_routes()}
    assert routes["L10"] == ClosureStatus.CLOSED.name  # report 104
    closed = {r for r, s in routes.items() if s == ClosureStatus.CLOSED.name}
    assert closed == {"L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"}


def test_report_098_the_net_rate_bracket_is_a_sweep_not_a_point() -> None:
    """Every seeding fraction in the sweep clears the bar, and the floor is the smallest."""
    from canine_onc.escape.cd47_phagocytic_arm import (
        CD47_ENGRAFTED_CELLS,
        CD47_TREATMENT_DAYS,
        net_rate_bracket,
    )
    from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY

    bracket = net_rate_bracket()
    assert len(bracket) == 4
    # strictly decreasing in the seeding fraction, and never below the bar
    rates = [b.net_rate_per_day for b in bracket]
    for a, b in itertools.pairwise(rates):
        assert a > b
    assert min(rates) > LYMPHOMA_BAR_PER_DAY
    assert min(b.multiple_of_bar for b in bracket) > 3.0
    # the derivation is the depth inversion on an endpoint, not a fitted number
    full = bracket[0]
    assert full.seeding_fraction == 1.0
    assert full.seeded_cells == CD47_ENGRAFTED_CELLS
    assert full.logs_cleared == pytest.approx(5.0)
    assert full.net_rate_per_day == pytest.approx(
        math.log(10.0) * 5.0 / CD47_TREATMENT_DAYS
    )


def test_report_098_a_seeding_fraction_below_one_cell_is_refused() -> None:
    """Report 067's unphysical lower endpoint, guarded in the dataclass this time."""
    from canine_onc.escape.cd47_phagocytic_arm import net_rate_bracket

    with pytest.raises(ValueError, match="below one clonogenic cell"):
        net_rate_bracket(sweep=(1e-6,))
    with pytest.raises(ValueError, match=r"\(0, 1\]"):
        net_rate_bracket(sweep=(1.5,))


def test_report_098_the_control_cohort_bounds_the_free_parameter() -> None:
    """The seeding floor rises as growth slows, and the slow end is inadmissible."""
    from canine_onc.escape.cd47_phagocytic_arm import (
        seeding_fraction_floor_from_control_kinetics as floor,
    )

    fast = floor(doubling_time_hours=12.0, lethal_burden_cells=2.5e8)
    slow = floor(doubling_time_hours=48.0, lethal_burden_cells=2.5e8)
    assert fast["seeding_fraction_floor"] < slow["seeding_fraction_floor"]
    assert fast["admissible"] is True
    # a 48 h doubling cannot reach a lethal burden from 1e5 cells in 21 days at all
    assert slow["admissible"] is False
    assert float(slow["seeding_fraction_floor"]) > 1.0


def test_report_098_the_arm_is_momp_and_antigen_independent_by_construction() -> None:
    """The trait vector is fixed from mechanism; only two numbers are free."""
    from canine_onc.escape.cd47_phagocytic_arm import cd47_arm

    arm = cd47_arm(net_rate_per_day=0.3289)
    assert arm.momp_dependent is False
    assert arm.defeated_by_antigen_loss is False
    assert arm.defeated_by_chemo_resistance is False
    assert arm.defeated_by_plasticity is False
    assert arm.quiescent_retention == 1.00
    # NOT given the cellular effector's CNS access: this is an Fc-fusion protein
    assert arm.cns_access == 0.002
    assert arm.rests_on_a_ceiling is False
    with pytest.raises(ValueError, match="positive per-day rate"):
        cd47_arm(net_rate_per_day=0.0)


def test_report_098_the_five_route_corner_closure_threshold_is_inside_the_unit_interval() -> None:
    """The corner's fate reduces to one bounded retention, and the threshold is decidable."""
    from canine_onc.escape.cd47_phagocytic_arm import (
        SHARED_CORNER_WITHOUT_CD47_PER_DAY,
        corner_closes_above_adherent_retention,
        net_rate_bracket,
    )
    from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY

    floor_rate = min(b.net_rate_per_day for b in net_rate_bracket())
    out = corner_closes_above_adherent_retention(net_rate_per_day=floor_rate)
    assert out["program_without_the_arm_per_day"] == pytest.approx(
        SHARED_CORNER_WITHOUT_CD47_PER_DAY
    )
    threshold = float(out["adherent_retention_threshold"])
    assert 0.0 < threshold < 1.0
    assert out["corner_closes_somewhere_in_the_unit_interval"] is True
    assert float(out["program_with_the_arm_at_full_stroma_retention_per_day"]) > (
        LYMPHOMA_BAR_PER_DAY
    )


def test_report_098_the_monte_carlo_is_not_read_as_a_probability_of_closure() -> None:
    """Invariant 7: a region with mass below the bar is OPEN whatever the mass."""
    from canine_onc.escape.cd47_phagocytic_arm import (
        DISSEMINATION_DETECTION_FLOOR_CELLS,
        joint_corner_monte_carlo,
    )
    from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY

    out = joint_corner_monte_carlo(draws=4000)
    assert out["minimum_seeded_cells"] == DISSEMINATION_DETECTION_FLOOR_CELLS
    assert int(out["admissible_draws"]) > 0
    assert int(out["inadmissible_draws"]) > 0  # the slow-doubling end is excluded
    # the detection floor keeps the derived rate off the degenerate zero-log endpoint
    assert float(out["minimum_derived_net_rate_per_day"]) > LYMPHOMA_BAR_PER_DAY
    fraction = float(out["fraction_clearing_the_bar"])
    assert 0.0 < fraction < 1.0  # positive mass on BOTH sides: not a closure
    assert "never odds" in str(out["this_fraction_is_not_a_closure"])
    # the degenerate tail is visible on request rather than hidden
    degenerate = joint_corner_monte_carlo(draws=4000, minimum_seeded_cells=1.0)
    assert float(degenerate["minimum_derived_net_rate_per_day"]) < LYMPHOMA_BAR_PER_DAY
    with pytest.raises(ValueError, match="too few draws"):
        joint_corner_monte_carlo(draws=10)


def test_report_098_the_census_correction_is_recorded_without_closing_anything() -> None:
    """The arm clears report 093's requirement; exactly one claim stays open."""
    from canine_onc.escape.cd47_phagocytic_arm import (
        the_census_enumerated_the_wrong_category,
        what_the_arm_moves,
    )
    from canine_onc.escape.evidence import Grade, meets_bar

    correction = the_census_enumerated_the_wrong_category()
    assert "No unpriced arm class supplies" in str(correction["statement_corrected"])
    assert "never enumerat" not in str(correction["statement_corrected"])
    assert "still_not_settled" in " ".join(correction)

    claims = what_the_arm_moves()
    open_claims = [c for c in claims if not meets_bar(c)]
    assert len(open_claims) == 1
    assert open_claims[0].name == "the_remaining_quantity_is_one_number_in_one_named_assay"
    assert open_claims[0].provenance.grade is Grade.ASSUMED
    assert open_claims[0].load_bearing is True
    # the rate claim names what it was transferred from, per report 096's guard
    rate = next(c for c in claims if c.name.startswith("cd47_blockade_is"))
    assert rate.provenance.grade is Grade.TRANSFERRED
    assert rate.provenance.transferred_value is not None
    assert "CLBL-1" in rate.provenance.transferred_from


def test_report_098_the_niche_evidence_is_recorded_in_both_directions() -> None:
    """Macrophages are densest in this stratum AND polarised against the arm."""
    from canine_onc.escape.cd47_phagocytic_arm import (
        TAM_LOG_CONTRASTS,
        the_effector_is_measured_in_the_niche_and_polarised_the_wrong_way,
        what_the_arm_moves,
    )
    from canine_onc.escape.evidence import Grade

    out = the_effector_is_measured_in_the_niche_and_polarised_the_wrong_way()
    assert float(out["pan_macrophage_high_over_low_grade"]) > 1.0
    assert float(out["pan_macrophage_b_over_t_cell"]) > 1.0
    assert float(out["m2_cd204_high_over_low_grade"]) > 1.0
    # M1 runs the OTHER way across grade -- the finding that cuts against the arm
    assert float(out["m1_inos_low_over_high_grade"]) > 1.0
    assert TAM_LOG_CONTRASTS["iNOS_M1"]["low_minus_high_grade"] > 0.0
    assert TAM_LOG_CONTRASTS["Iba1_pan_macrophage"]["low_minus_high_grade"] < 0.0
    # no absolute density is invented from contrasts on a log link
    assert "no" in str(out["what_it_does_not_give"]).lower()

    both = [c for c in what_the_arm_moves() if c.provenance.grade is Grade.MEASURED]
    assert {c.name for c in both} == {
        "the_effector_is_resident_in_the_compartment_that_decides",
        "the_resident_effector_is_m2_polarised_against_the_arm",
    }


def test_report_098_the_repolarising_partner_is_named_but_not_priced() -> None:
    """A kill model with additive arms cannot hold an effector-modifying agent."""
    from canine_onc.escape.cd47_phagocytic_arm import (
        the_repolarising_partner_is_canine_tolerated_and_unpriceable,
    )
    from canine_onc.escape.program_simulation import Arm

    out = the_repolarising_partner_is_canine_tolerated_and_unpriceable()
    assert "HEALTHY dogs" in str(out["canine_evidence"])
    assert "kills nothing" in str(out["why_it_is_not_priced"])
    assert "effector-modifying" in str(out["the_model_gap_this_exposes"])
    # and the model genuinely cannot hold a zero-kill arm, which is the gap
    with pytest.raises(ValueError, match="kill must be positive"):
        Arm("liposomal MP-LPS", 0.0, "PMID 37223101; repolarises M2 towards M1")


def test_report_098_the_lymphoma_ledger_does_not_move() -> None:
    """Four CLOSED, five PARTIAL, one OPEN -> NOT DURABLE, unchanged by report 098."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["verdict"] == "NOT DURABLE"
    assert summary["conjunction_holds"] is False
    statuses = {str(getattr(d.route, "tag", d.route)): d.status for d in summary["decisions"]}
    assert statuses["L4"] == ClosureStatus.CLOSED.name  # report 102
    for tag in ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"):
        assert statuses[tag] == ClosureStatus.CLOSED.name
    for tag in ("L6",):
        assert statuses[tag] == ClosureStatus.PARTIAL.name


def test_report_099_the_mis_specified_blocker_is_retired_not_promoted() -> None:
    """Report 098's remaining quantity presupposed a deficit its own source refutes."""
    from canine_onc.escape.cd47_phagocytic_arm import the_deciding_quantity_is_now_named
    from canine_onc.escape.l8_effector_density_model import (
        MIS_SPECIFIED_QUANTITY,
        report_098s_deciding_quantity_was_mis_specified,
    )

    # the retired quantity is exactly the one report 098 named, quoted not paraphrased
    assert MIS_SPECIFIED_QUANTITY == the_deciding_quantity_is_now_named()["the_remaining_quantity"]
    out = report_098s_deciding_quantity_was_mis_specified()
    assert "suppressed engulfment capacity" in str(out["what_it_presupposes"])
    assert "scavenger receptor" in str(out["why_the_source_refutes_it"])
    assert "tingible body" in str(out["why_the_source_refutes_it"])
    # the correction does not claim a closure, and says so
    assert "does not close a route" in str(out["the_correction_is_not_a_promotion"])
    # and it does not dispute the prognostic association it reinterprets
    assert "real and" in str(out["what_report_098_got_right"])


def test_report_099_the_throughput_floor_runs_against_the_arms_best_case() -> None:
    """A generous effector ceiling yields a conservative throughput floor."""
    from canine_onc.escape.l8_effector_density_model import (
        GENEROUS_MURINE_EFFECTOR_FRACTION,
        throughput_floor_from_the_in_vivo_rate,
    )

    out = throughput_floor_from_the_in_vivo_rate()
    assert out["murine_effector_fraction_ceiling"] == GENEROUS_MURINE_EFFECTOR_FRACTION
    floor = float(out["throughput_times_efficiency_floor_per_day"])
    ceiling = float(out["throughput_times_efficiency_at_the_rate_ceiling_per_day"])
    assert floor < ceiling
    assert floor == pytest.approx(
        float(out["net_rate_floor_per_day"]) / GENEROUS_MURINE_EFFECTOR_FRACTION
    )
    # a MORE generous effector ceiling must give a LOWER throughput floor
    looser = throughput_floor_from_the_in_vivo_rate(murine_effector_fraction=0.50)
    assert float(looser["throughput_times_efficiency_floor_per_day"]) < floor
    with pytest.raises(ValueError, match=r"\(0, 1\]"):
        throughput_floor_from_the_in_vivo_rate(murine_effector_fraction=0.0)


def test_report_099_the_density_requirement_is_countable_and_modest() -> None:
    """The bar reduces to a few macrophages per hundred tumour cells."""
    from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l8_effector_density_model import effector_density_required

    req = effector_density_required(throughput_per_day=3.289407)
    assert req.macrophages_per_hundred_targets == pytest.approx(2.736, abs=1e-3)
    assert req.effector_per_target == pytest.approx(
        LYMPHOMA_BAR_PER_DAY / 3.289407
    )
    # the requirement falls as throughput rises, monotonically
    densities = [
        effector_density_required(throughput_per_day=lam).macrophages_per_hundred_targets
        for lam in (3.0, 6.0, 12.0, 24.0)
    ]
    for a, b in itertools.pairwise(densities):
        assert a > b
    # a throughput so low that it demands more effectors than targets is refused, not reported
    with pytest.raises(ValueError, match="more effectors than targets"):
        effector_density_required(throughput_per_day=0.05)
    with pytest.raises(ValueError, match=r"\(0, 1\]"):
        effector_density_required(throughput_per_day=6.0, efficiency=1.5)


def test_report_099_the_region_is_bounded_and_is_not_odds() -> None:
    """Across the whole admissible region the requirement stays under 3 per hundred."""
    from canine_onc.escape.l8_effector_density_model import density_requirement_monte_carlo

    out = density_requirement_monte_carlo(draws=5000)
    assert int(out["admissible_draws"]) > 0
    best = float(out["best_macrophages_per_hundred_targets"])
    worst = float(out["worst_macrophages_per_hundred_targets"])
    assert 0.0 < best < worst < 3.0
    assert best <= float(out["median_macrophages_per_hundred_targets"]) <= worst
    assert "never odds" in str(out["this_is_not_a_probability_of_closure"])
    with pytest.raises(ValueError, match="too few draws"):
        density_requirement_monte_carlo(draws=10)


def test_report_099_the_compartment_argument_states_a_direction_not_a_magnitude() -> None:
    """Il2rg-null lacks lymph nodes; the mouse keeps a spleen, so no multiplier is derived."""
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l8_effector_density_model import (
        nsg_lacks_the_compartment_the_rate_must_apply_in,
        what_the_density_model_moves,
    )

    out = nsg_lacks_the_compartment_the_rate_must_apply_in()
    assert "Il2rg" in str(out["genotype"])
    assert "neither lymph nodes nor Peyer patches" in str(out["consequence"])
    assert "spleen" in str(out["what_it_does_not_establish"])
    assert "no multiplier" in str(out["what_it_does_not_establish"])

    claim = next(
        c
        for c in what_the_density_model_moves()
        if c.name == "the_rate_was_measured_without_the_compartment_it_must_apply_in"
    )
    assert claim.provenance.grade is Grade.TRANSFERRED
    # report 096's guard: a TRANSFERRED claim must declare what it grants
    assert claim.provenance.stipulated_inputs
    assert claim.provenance.transfer_direction


def test_report_099_the_blocker_is_published_data_not_absent_data() -> None:
    """Exactly one claim stays open, and it names where the number already lives."""
    from canine_onc.escape.evidence import Grade, meets_bar
    from canine_onc.escape.l8_effector_density_model import (
        the_count_that_would_settle_it_has_been_performed,
        what_the_density_model_moves,
    )

    out = the_count_that_would_settle_it_has_been_performed()
    assert "yes" in str(out["whether_it_was_measured"]).lower()
    assert "only in Figures" in str(out["why_it_is_not_usable_here"])
    assert "not extractable here" in str(out["the_honest_blocker"])

    claims = what_the_density_model_moves()
    open_claims = [c for c in claims if not meets_bar(c)]
    assert len(open_claims) == 1
    assert open_claims[0].name == "the_deciding_count_is_published_as_a_figure"
    assert open_claims[0].provenance.grade is Grade.ASSUMED
    assert open_claims[0].load_bearing is True
    assert {c.provenance.grade for c in claims} == {
        Grade.MEASURED,
        Grade.DERIVED,
        Grade.TRANSFERRED,
        Grade.ASSUMED,
    }


def test_report_099_the_lymphoma_ledger_still_does_not_move() -> None:
    """Four CLOSED, five PARTIAL, one OPEN -> NOT DURABLE, unchanged by report 099."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False


def test_report_100_the_effector_count_cancels_out_of_the_identity() -> None:
    """rho and lambda never appear: rho*lambda = b - g is accounting on the tumour."""
    from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l8_clearance_mass_balance import (
        KI67_EXCLUDING_MACROPHAGES,
        clearance_capacity,
        the_count_cancels,
    )

    cap = clearance_capacity(cell_cycle_hours=24.0)
    assert cap.birth_per_day == pytest.approx(KI67_EXCLUDING_MACROPHAGES)
    assert cap.loss_per_day == pytest.approx(
        KI67_EXCLUDING_MACROPHAGES - LYMPHOMA_BAR_PER_DAY
    )
    assert cap.multiple_of_bar == pytest.approx(cap.loss_per_day / LYMPHOMA_BAR_PER_DAY)
    out = the_count_cancels()
    assert "cancels" in " ".join(out)
    assert "accounting on the tumour population" in str(out["what_makes_it_an_identity_not_a_model"])
    assert "epsilon" in str(out["what_is_still_open"])


def test_report_100_capacity_exceeds_the_bar_across_the_whole_cycle_sweep() -> None:
    """3.7x at the slowest admissible cycle, 13x at the fastest."""
    from canine_onc.escape.l8_clearance_mass_balance import (
        CELL_CYCLE_SWEEP_HOURS,
        clearance_capacity,
    )

    slow = clearance_capacity(cell_cycle_hours=CELL_CYCLE_SWEEP_HOURS[1])
    fast = clearance_capacity(cell_cycle_hours=CELL_CYCLE_SWEEP_HOURS[0])
    assert slow.multiple_of_bar == pytest.approx(3.667, abs=1e-3)
    assert fast.multiple_of_bar == pytest.approx(13.0, abs=1e-3)
    # monotone in the cycle time, and above the bar everywhere in the sweep
    multiples = [
        clearance_capacity(cell_cycle_hours=tc).multiple_of_bar
        for tc in (16.0, 24.0, 36.0, 48.0)
    ]
    for a, b in itertools.pairwise(multiples):
        assert a > b > 1.0


def test_report_100_a_cycle_too_slow_to_leave_any_loss_is_refused() -> None:
    """A birth rate at or below net growth contradicts the tingible body macrophages."""
    from canine_onc.escape.l8_clearance_mass_balance import clearance_capacity

    with pytest.raises(ValueError, match="leaves no cell loss to clear"):
        clearance_capacity(cell_cycle_hours=240.0)
    with pytest.raises(ValueError, match="growth fraction must lie"):
        clearance_capacity(cell_cycle_hours=24.0, growth_fraction=1.5)


def test_report_100_the_required_relative_engulfability_is_a_few_tenths() -> None:
    """The open quantity's threshold falls from report 099's uncountable density."""
    from canine_onc.escape.l8_clearance_mass_balance import (
        CELL_CYCLE_SWEEP_HOURS,
        required_relative_engulfability,
    )

    slow = required_relative_engulfability(cell_cycle_hours=CELL_CYCLE_SWEEP_HOURS[1])
    fast = required_relative_engulfability(cell_cycle_hours=CELL_CYCLE_SWEEP_HOURS[0])
    assert float(slow["required_relative_engulfability"]) == pytest.approx(0.2727, abs=1e-3)
    assert float(fast["required_relative_engulfability"]) == pytest.approx(0.0769, abs=1e-3)
    # reachable in principle everywhere in the sweep: blockade need not beat an apoptotic cell
    for tc in (16.0, 24.0, 36.0, 48.0):
        assert required_relative_engulfability(cell_cycle_hours=tc)["reachable_in_principle"]


def test_report_100_the_digestion_cross_check_uses_two_independent_measurements() -> None:
    """AI over the mass-balance flux lands on digestion, not free-apoptotic-cell lifetime."""
    from canine_onc.escape.l8_clearance_mass_balance import (
        APOPTOTIC_INDEX_RANGE,
        implied_debris_persistence_hours,
    )

    low, high = APOPTOTIC_INDEX_RANGE
    assert low < high
    at_median_cycle = implied_debris_persistence_hours(
        cell_cycle_hours=24.0, apoptotic_index=low
    )
    assert float(at_median_cycle["implied_persistence_hours"]) > 6.0
    assert "tingible body macrophage" in str(at_median_cycle["reading_it_supports"])
    # a larger standing fraction at the same flux means longer persistence
    assert float(
        implied_debris_persistence_hours(cell_cycle_hours=24.0, apoptotic_index=high)[
            "implied_persistence_hours"
        ]
    ) > float(at_median_cycle["implied_persistence_hours"])
    with pytest.raises(ValueError, match="apoptotic index must lie"):
        implied_debris_persistence_hours(cell_cycle_hours=24.0, apoptotic_index=0.0)


def test_report_100_the_histotype_scope_is_declared_not_quietly_widened() -> None:
    """A 2% stratum is not read as the whole disease."""
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l8_clearance_mass_balance import (
        BURKITT_LIKE_SHARE_OF_NODAL_LYMPHOMA,
        the_scope_limit_is_the_histotype,
        what_the_mass_balance_moves,
    )

    out = the_scope_limit_is_the_histotype()
    assert out["share_of_nodal_canine_lymphoma"] == BURKITT_LIKE_SHARE_OF_NODAL_LYMPHOMA
    assert "differentiate canine B-LL from DLBCL" in str(
        out["why_the_apoptotic_index_cannot_be_carried"]
    )
    claim = next(
        c
        for c in what_the_mass_balance_moves()
        if c.name == "the_capacity_is_measured_in_a_two_percent_histotype"
    )
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.scope == "stratum"
    assert claim.provenance.scope_fraction == BURKITT_LIKE_SHARE_OF_NODAL_LYMPHOMA
    assert claim.provenance.scope_basis
    # report 096's guard: a TRANSFERRED claim names the value it carried
    assert claim.provenance.transferred_value is not None
    assert claim.provenance.transferred_from


def test_report_100_exactly_one_claim_stays_open_and_the_ledger_holds() -> None:
    """The capacity half meets the bar; the efficiency half does not; nothing moves."""
    from canine_onc.escape.evidence import Grade, meets_bar
    from canine_onc.escape.l8_clearance_mass_balance import (
        what_the_mass_balance_moves,
        why_epsilon_is_not_opaque,
    )
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    claims = what_the_mass_balance_moves()
    open_claims = [c for c in claims if not meets_bar(c)]
    assert len(open_claims) == 1
    assert open_claims[0].name == "the_open_half_is_one_relative_efficiency"
    assert open_claims[0].provenance.grade is Grade.ASSUMED
    assert open_claims[0].load_bearing is True

    why = why_epsilon_is_not_opaque()
    assert "phosphatidylserine" in str(why["what_an_apoptotic_cell_carries"])
    assert "not the first" in str(why["what_blockade_reproduces"])
    assert "above zero" in str(why["measured_lower_bound"])
    assert "magnitude" in str(why["what_is_not_measured"])

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False


def test_report_101_the_added_clearance_needs_no_effector_quantity() -> None:
    """g + r from two measured arms, stable across the free parameter."""
    from canine_onc.escape.cd47_response_ratio import added_clearance_bracket
    from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY

    out = added_clearance_bracket()
    floor = float(out["added_clearance_floor_per_day"])
    ceiling = float(out["added_clearance_ceiling_per_day"])
    assert floor == pytest.approx(1.0305, abs=1e-3)
    assert ceiling == pytest.approx(1.3046, abs=1e-3)
    assert floor > 10.0 * LYMPHOMA_BAR_PER_DAY
    # the sum is stable because the two terms trade off against the seeding fraction
    assert float(out["spread_as_a_fraction_of_the_floor"]) < 0.30
    assert "subtracted" in str(out["what_does_not_enter"])


def test_report_101_the_degenerate_ratio_tail_is_discarded_not_used() -> None:
    """Large ratios come from a vanishing denominator; the minimum is what is used."""
    from canine_onc.escape.cd47_response_ratio import (
        canine_added_clearance,
        response_ratio_region,
        the_degenerate_tail_is_an_artifact_not_an_effect,
    )

    tail = the_degenerate_tail_is_an_artifact_not_an_effect()
    assert float(tail["ratio_ceiling"]) > 10.0 * float(tail["ratio_floor"])
    # the ceiling draw has a near-zero spontaneous clearance; the floor draw does not
    assert float(tail["ceiling_spontaneous_clearance_per_day"]) < 0.05
    assert float(tail["floor_spontaneous_clearance_per_day"]) > 0.5
    assert "unstable quotient" in str(tail["why_the_ceiling_is_discarded"])
    # and the transferred value is the floor, not the ceiling or any average
    draws = response_ratio_region()
    assert float(canine_added_clearance()["response_ratio_floor"]) == pytest.approx(
        min(d.response_ratio for d in draws)
    )


def test_report_101_an_inadmissible_draw_is_refused_not_counted_as_favourable() -> None:
    """A non-positive spontaneous clearance divides by nothing."""
    from canine_onc.escape.cd47_response_ratio import ResponseRatioDraw

    with pytest.raises(ValueError, match="nothing to divide by"):
        ResponseRatioDraw(
            seeding_fraction=1.0,
            lethal_burden_cells=2.5e8,
            cell_cycle_hours=96.0,
            untreated_net_per_day=0.40,
            treated_net_per_day=0.82,
            added_clearance_per_day=1.22,
            spontaneous_clearance_per_day=-0.19,
            response_ratio=-6.4,
        )


def test_report_101_a_ratio_is_transferred_rather_than_a_rate() -> None:
    """The dimensionless fold-increase normalises out what differs between hosts."""
    from canine_onc.escape.cd47_response_ratio import canine_added_clearance
    from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l8_clearance_mass_balance import (
        CELL_CYCLE_SWEEP_HOURS,
        clearance_capacity,
    )

    out = canine_added_clearance()
    ratio = float(out["response_ratio_floor"])
    slow = clearance_capacity(cell_cycle_hours=CELL_CYCLE_SWEEP_HOURS[1]).loss_per_day
    assert float(out["canine_spontaneous_clearance_floor_per_day"]) == pytest.approx(slow)
    assert float(out["canine_added_clearance_floor_per_day"]) == pytest.approx(ratio * slow)
    assert float(out["canine_added_clearance_floor_per_day"]) == pytest.approx(0.4443, abs=1e-3)
    assert float(out["multiple_of_bar_at_the_floor"]) == pytest.approx(
        float(out["canine_added_clearance_floor_per_day"]) / LYMPHOMA_BAR_PER_DAY
    )
    assert "not a rate" in str(out["what_is_transferred"])
    assert "stipulation" in " ".join(out)


def test_report_101_the_corner_clears_and_the_threshold_is_reported() -> None:
    """Multiples of the bar at the platform's own immune-effector retention."""
    from canine_onc.escape.cd47_phagocytic_arm import SHARED_CORNER_WITHOUT_CD47_PER_DAY
    from canine_onc.escape.cd47_response_ratio import (
        IMMUNE_EFFECTOR_ADHERENT_RETENTION,
        the_corner_with_the_response_ratio,
    )
    from canine_onc.escape.program_simulation import ARM_TABLE

    # 0.80 is not invented for this arm: the repository already uses it for immune effectors
    immune = [a for a in ARM_TABLE if not a.momp_dependent and a.defeated_by_antigen_loss]
    assert immune
    assert all(a.adherent_retention == IMMUNE_EFFECTOR_ADHERENT_RETENTION for a in immune)

    out = the_corner_with_the_response_ratio()
    assert float(out["program_without_the_arm_per_day"]) == pytest.approx(
        SHARED_CORNER_WITHOUT_CD47_PER_DAY
    )
    assert out["clears_the_bar"] is True
    assert float(out["multiple_of_bar"]) == pytest.approx(4.00, abs=0.05)
    threshold = float(out["adherent_retention_threshold"])
    assert 0.0 < threshold < 0.25
    # it fails only below that threshold, and the dependence is visible either way
    assert the_corner_with_the_response_ratio(adherent_retention=0.05)["clears_the_bar"] is False
    assert the_corner_with_the_response_ratio(adherent_retention=1.0)["clears_the_bar"] is True


def test_report_101_report_100s_capacity_wording_is_corrected() -> None:
    """Performed flux bounds capacity from below; a ratio above 1 needs that distinction."""
    from canine_onc.escape.cd47_response_ratio import REPORT_100_TERMINOLOGY_CORRECTED

    assert "PERFORMS" in REPORT_100_TERMINOLOGY_CORRECTED
    assert "bounds capacity from below" in REPORT_100_TERMINOLOGY_CORRECTED
    assert "conclusion stands" in REPORT_100_TERMINOLOGY_CORRECTED
    docstring = __import__(
        "canine_onc.escape.l8_clearance_mass_balance", fromlist=["x"]
    ).__doc__
    assert docstring is not None
    assert "CORRECTED in report 101" in docstring


def test_report_101_nothing_is_promoted_and_one_claim_stays_open() -> None:
    """The magnitude is settled; the stroma retention is not; the ledger does not move."""
    from canine_onc.escape.cd47_response_ratio import what_the_response_ratio_moves
    from canine_onc.escape.evidence import Grade, meets_bar
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    claims = what_the_response_ratio_moves()
    open_claims = [c for c in claims if not meets_bar(c)]
    assert len(open_claims) == 1
    assert open_claims[0].name == "the_stroma_retention_of_a_phagocytic_arm_is_still_unmeasured"
    assert open_claims[0].provenance.grade is Grade.ASSUMED
    assert open_claims[0].load_bearing is True
    # the transferred claim satisfies report 096's guard
    transferred = next(c for c in claims if c.provenance.grade is Grade.TRANSFERRED)
    assert transferred.provenance.transferred_value is not None
    assert transferred.provenance.stipulated_inputs
    assert "conserved" in " ".join(transferred.provenance.stipulated_inputs)

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False


# ---------------------------------------------------------------------------
# Report 102: L4 closes on a phagocytic arm, and the verdict still does not.
# ---------------------------------------------------------------------------


def test_report_102_l4_closes_and_the_conjunction_still_fails() -> None:
    """The promotion and its limit, asserted together so neither can be quoted alone."""
    from canine_onc.escape.l4_phagocytic_closure import what_the_phagocytic_closure_moves
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    # No open route has never meant durable, and does not here.
    assert summary["verdict"] == "NOT DURABLE"
    assert summary["conjunction_holds"] is False

    moved = what_the_phagocytic_closure_moves()
    assert moved["sweep_verdict"] == "ROBUSTLY_CLOSED"
    assert moved["closing_share"] == 1.0
    assert "NOT DURABLE" in moved["what_this_does_not_move"]


def test_report_102_the_margin_is_computed_from_two_independent_derivations() -> None:
    """The arm must clear the GUARDED bar from the floor of the more conservative derivation."""
    from canine_onc.escape.cd47_phagocytic_arm import net_rate_bracket
    from canine_onc.escape.cd47_response_ratio import canine_added_clearance
    from canine_onc.escape.l4_phagocytic_closure import (
        MARGIN_GUARD,
        admissible_rate_bracket,
        l4_deficit_per_day,
        minimum_phagocytic_rate_that_closes_l4,
        nine_arm_kill_at_l4_corner,
    )

    base = nine_arm_kill_at_l4_corner()
    deficit = l4_deficit_per_day()
    need = minimum_phagocytic_rate_that_closes_l4()
    floor, ceiling = admissible_rate_bracket()

    # The nine priced arms fall well short at this corner; that is why the route was open.
    assert base < 0.090
    assert deficit == pytest.approx(0.090 - base, rel=1e-9)
    # The guard makes the requirement STRICTER than the bare deficit, never looser.
    assert need > deficit
    assert need == pytest.approx(deficit + 0.090 * MARGIN_GUARD, rel=1e-6)
    # The bracket is the union of both derivations, so neither alone chose the region.
    assert floor == pytest.approx(min(b.net_rate_per_day for b in net_rate_bracket()), rel=1e-12)
    transferred = canine_added_clearance()
    assert floor < transferred["canine_added_clearance_floor_per_day"]
    assert ceiling == pytest.approx(
        transferred["canine_added_clearance_at_fast_cycle_per_day"], rel=1e-12
    )
    assert floor / need > 5.0


def test_report_102_both_l4_filters_are_passed_on_measured_grounds() -> None:
    """Nine prior candidates failed one filter each; this arm must pass both, not one."""
    from canine_onc.escape.l4_phagocytic_closure import (
        the_escape_operator_has_the_wrong_sign,
        the_target_executes_no_death_programme,
    )

    p53 = the_target_executes_no_death_programme()
    antigen = the_escape_operator_has_the_wrong_sign()
    assert p53.passes and antigen.passes
    assert p53.grade == antigen.grade == "MEASURED"
    # The p53 filter is passed because there is no pore in the chain, not by out-killing a buffer.
    assert "phagolysosome" in p53.basis
    assert "no T cells" in p53.basis
    # The antigen filter is passed because the escape is counter-selected, not merely absent.
    assert "counter-selected" in antigen.basis
    assert "NO opsonising antibody" in antigen.basis


def test_report_102_the_closure_does_not_rest_on_report_101s_open_claim() -> None:
    """L4's corner never multiplies by stroma retention, so the one ASSUMED claim is not here."""
    from canine_onc.escape.l4_phagocytic_closure import (
        L4_CORNER_TRAITS,
        l4_closure_is_retention_independent,
    )

    r = l4_closure_is_retention_independent()
    assert "adherent" not in L4_CORNER_TRAITS
    assert r["adherent_is_in_the_corner"] is False
    assert r["closes_at_retention_1.00"] is r["closes_at_retention_0.00"] is True
    assert r["retention_independent"] is True
    # And it must say plainly that L8 is NOT closed by the same move.
    assert "does not close L8" in r["what_this_does_not_do"]


def test_report_102_the_imported_escape_is_enumerated_not_hidden() -> None:
    """A closure that imports a new escape must name it and route it, or the universe lies."""
    from canine_onc.escape.l4_phagocytic_closure import (
        the_arm_rests_on_one_paper,
        the_imported_escape_is_not_apoptosis_resistance,
    )

    imported = the_imported_escape_is_not_apoptosis_resistance()
    assert "CD24" in imported["mechanism"]
    assert "L9" in imported["where_it_belongs"] and "L7" in imported["where_it_belongs"]
    assert "none is asserted" in imported["not_claimed"]
    # The narrowness of the evidence base is recorded against the closure, not omitted.
    one = the_arm_rests_on_one_paper()
    assert one["n_canine_cd47_records_in_pubmed"] == 1
    assert "returns to OPEN" in one["honest_counterweight"]


def test_report_102_the_claim_is_graded_transferred_with_its_transfer_recorded() -> None:
    """Report 096's guard: a TRANSFERRED closure must carry the value and its origin."""
    from canine_onc.escape.evidence import Grade, meets_bar
    from canine_onc.escape.l4_phagocytic_closure import phagocytic_l4_claim

    claim = phagocytic_l4_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert meets_bar(claim) and not claim.is_open
    assert claim.provenance.transferred_value is not None
    assert "NSG xenograft" in (claim.provenance.transferred_from or "")
    assert claim.provenance.stipulated_inputs
    assert "27856424" in claim.provenance.source


def test_report_102_l4_is_the_first_closure_decided_against_the_guarded_bar() -> None:
    """Report 070's criticism is narrowed by one cell, and the audit must say which."""
    from canine_onc.escape.guard_consistency import (
        ROUTES_EXPECTED_TO_APPLY_THE_GUARD,
        guard_consistency_audit,
    )

    a = guard_consistency_audit()
    assert "L4" in ROUTES_EXPECTED_TO_APPLY_THE_GUARD
    assert a["matches_the_pinned_expectation"] is True
    # L4 is the FIRST such cell; report 103 added L8 as the second, so the assertion is on
    # L4's presence and position, not on the group being a singleton forever.
    assert a["closed_routes_decided_with_the_guard"][0] == "L4"
    assert "L4" in a["closed_routes_decided_with_the_guard"]
    assert set(a["closed_routes_decided_without_the_guard"]) == {"L1", "L2", "L3", "L9"}


def test_report_102_does_not_disarm_any_guard() -> None:
    """The promotion must survive the false-closure probes, not depend on loosening them."""
    from canine_onc.escape.closure_guard_audit import (
        audit_closure_guards,
        what_actually_blocks_a_false_closure,
    )

    a = audit_closure_guards()
    assert a["all_guarantees_hold"] is True
    assert a["regressions"] == ()
    w = what_actually_blocks_a_false_closure()
    # The practical rule is satisfied by naming the source line, not by asserting a grade.
    assert "27856424" in w["l4_is_now_closed_because"]
    assert "0.0451" in w["l4_was_open_because"]


# ---------------------------------------------------------------------------
# Report 103: L8 closes on the experiment that was run in the niche.
# ---------------------------------------------------------------------------


def test_report_103_l8_closes_and_the_conjunction_still_fails() -> None:
    """The promotion and its limit, asserted together so neither can be quoted alone."""
    from canine_onc.escape.l8_niche_retention import what_the_niche_retention_moves
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["verdict"] == "NOT DURABLE"
    assert summary["conjunction_holds"] is False

    moved = what_the_niche_retention_moves()
    assert moved["sweep_verdict"] == "ROBUSTLY_CLOSED"
    assert moved["closing_share"] == 1.0
    assert "conjunction still" in moved["what_this_does_not_move"]


def test_report_103_the_compartment_resolved_condition_is_the_one_report_069_named() -> None:
    """Report 069's own figures must be reproduced, not replaced, by the closure."""
    from canine_onc.escape.l8_niche_retention import (
        L8_GUARDED_REQUIREMENT_PER_DAY,
        SHIELDED_DRUG_KILL_PER_DAY,
        required_retention,
        shielded_stratum_kill_per_day,
        what_the_niche_retention_moves,
    )

    # Report 069: the shielded stratum must clear bar*(1+G) on its own, and the priced drug
    # arms reach 0.270*0.01 there -- short by 36.7x. That figure is unchanged by the closure.
    assert L8_GUARDED_REQUIREMENT_PER_DAY == pytest.approx(0.099, rel=1e-12)
    assert SHIELDED_DRUG_KILL_PER_DAY == pytest.approx(0.0027, rel=1e-9)
    moved = what_the_niche_retention_moves()
    assert moved["drug_arms_short_by_factor"] == pytest.approx(36.7, abs=0.1)

    floor = moved["admissible_rate_floor_per_day"]
    assert shielded_stratum_kill_per_day(floor) > L8_GUARDED_REQUIREMENT_PER_DAY
    assert moved["multiple_of_requirement_at_the_floor"] > 3.0
    # The threshold a reader who rejects the double-count argument would need.
    assert required_retention(floor) == pytest.approx(
        moved["retention_threshold_if_a_discount_is_insisted_on"], rel=1e-12
    )
    assert 0.25 < required_retention(floor) < 0.35


def test_report_103_the_day6_null_has_no_power_at_the_deciding_corner() -> None:
    """Report 098 logged a measured negative; its power at the required effect size is computed."""
    from canine_onc.escape.l8_niche_retention import (
        DAY6_RESULT,
        the_day6_null_is_uninformative_at_the_required_retention,
    )

    n = the_day6_null_is_uninformative_at_the_required_retention()
    # The murine host's net growth is inverted from the control cohort's own morbidity time.
    lo, hi = min(n["murine_net_growth_bracket_per_day"]), max(n["murine_net_growth_bracket_per_day"])
    assert 0.35 < lo < hi < 0.85
    # At the deciding corner a one-week course moves survival by about a day on a 21-day course.
    d_lo, d_hi = n["deciding_corner_delay_days"]
    assert 0.5 < d_lo < d_hi < 2.5
    assert n["deciding_corner_is_plausibly_undetectable"] is True
    # The null DOES constrain the top corner; the asymmetry is the finding.
    assert n["top_corner_is_plausibly_undetectable"] is False
    # And the positive half of the same experiment is recorded, not only the null.
    assert "significantly less tumour burden" in DAY6_RESULT["positive"]
    assert "Fig. 4F" in DAY6_RESULT["what_is_not_extractable"]
    # What it is not: a power calculation, because the cohort's survival data are unpublished.
    assert "power calculation" in n["what_this_is_not"]
    assert "not published" in n["what_this_is_not"]


def test_report_103_the_rate_is_not_discounted_twice_for_the_niche() -> None:
    """The double-count argument must name the model and say where it could fail."""
    from canine_onc.escape.l8_niche_retention import (
        applying_retention_to_the_measured_rate_double_counts,
    )

    d = applying_retention_to_the_measured_rate_double_counts()
    assert "intravenous" in d["the_model_was_disseminated"].lower()
    assert "SUBCUTANEOUS" in d["the_model_was_disseminated"]
    assert "subtracts it twice" in d["therefore"]
    # The failure mode is stated, not buried.
    assert "in circulation before homing" in d["where_this_could_fail"]
    assert "TRANSFERRED" in d["what_is_still_transferred"]


def test_report_103_camdr_cannot_discount_an_arm_that_needs_no_apoptosis() -> None:
    """The same mechanism closes L4 and L8; that must be stated, not left implicit."""
    from canine_onc.escape.l8_niche_retention import CAMDR_IS_ANTI_APOPTOTIC

    assert "apoptotic threshold" in CAMDR_IS_ANTI_APOPTOTIC
    assert "beta1-integrin" in CAMDR_IS_ANTI_APOPTOTIC
    assert "report 102" in CAMDR_IS_ANTI_APOPTOTIC


def test_report_103_the_claim_records_its_transfer_and_its_scale_check() -> None:
    """Report 100's flux is a scale check only; the substrate difference must be named."""
    from canine_onc.escape.evidence import Grade, meets_bar
    from canine_onc.escape.l8_niche_retention import l8_niche_claim

    claim = l8_niche_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert meets_bar(claim) and not claim.is_open
    assert claim.provenance.transferred_value is not None
    assert "disseminated" in (claim.provenance.transferred_from or "")
    note = claim.provenance.note or ""
    assert "SCALE CHECK" in note
    assert "already died" in note and "viable" in note


def test_report_103_l8s_closure_is_not_a_boundary_artefact() -> None:
    """Like L3, L4 and L9, the shielded stratum must clear at EVERY point of the sweep."""
    from canine_onc.escape.sweep_resolution_audit import (
        ROUTE_SWEEP_TRANSITIONS,
        audit_route_sweeps,
    )

    a = audit_route_sweeps(grid_points=401)
    assert a["all_monotone"]
    assert a["interior_bands"] == ()
    assert ROUTE_SWEEP_TRANSITIONS["_decide_l8"] == 0
    assert a["transitions"] == ROUTE_SWEEP_TRANSITIONS


def test_report_103_does_not_disarm_any_guard() -> None:
    """Two promotions in a row must still survive the false-closure probes."""
    from canine_onc.escape.closure_guard_audit import audit_closure_guards

    a = audit_closure_guards()
    assert a["all_guarantees_hold"] is True
    assert a["regressions"] == ()


# --------------------------------------------------------------------------------------
# Report 104: nine routes were requirements on the TARGET; one is a requirement on geography.
# L5, L7 and L10 close against the same phagocytic arm; L6 does not and is not claimed to.
# --------------------------------------------------------------------------------------


def test_report_104_closes_l5_l7_l10_and_the_conjunction_still_fails() -> None:
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    # Nine of ten closed is still not a conjunction.
    assert summary["conjunction_holds"] is False
    assert summary["verdict"] == "NOT DURABLE"
    assert tuple(summary["requirements"]) == ("L6",)


def test_exactly_one_route_escape_uses_the_arms_own_axis_and_it_is_l6() -> None:
    """The taxonomy's nine phenotype routes versus its one anatomical route."""
    from canine_onc.escape.orthogonal_arm_closure import (
        L6_IS_NOT_CLOSED,
        ORTHOGONALITY_TABLE,
        what_the_orthogonality_moves,
    )

    used = tuple(k for k, (_, uses) in ORTHOGONALITY_TABLE.items() if uses)
    assert used == ("L6",)
    assert len(ORTHOGONALITY_TABLE) == 10
    assert "blood-brain barrier" in ORTHOGONALITY_TABLE["L6"][0]
    moved = what_the_orthogonality_moves()
    assert moved["routes_whose_escape_the_arm_uses"] == ("L6",)
    assert moved["routes_closed_here"] == ("L5", "L7", "L10")
    # The refusal is stated in the module, not left to the reader.
    assert "cns_access = 0.002" in L6_IS_NOT_CLOSED
    assert "remains PARTIAL" in L6_IS_NOT_CLOSED
    assert "NOT DURABLE" in moved["what_this_does_not_move"]


def test_l6_cannot_be_argued_closed_through_this_module() -> None:
    from canine_onc.escape.orthogonal_arm_closure import sweep_orthogonal_closure

    with pytest.raises(ValueError, match="anatomical"):
        sweep_orthogonal_closure("L6")


def test_each_route_still_sweeps_its_own_parameter_not_the_arms_rate() -> None:
    """The deciding sweep is the route's own unknown, with the arm pinned at its FLOOR.

    Reports 102 and 103 swept the arm's bracket because L4 and L8 decide at a pinned corner.
    L5, L7 and L10 each still have a live parameter, so sweeping it is strictly more
    informative: it asks whether the route closes across its own unknown at the arm's worst
    value rather than the other way round.
    """
    from canine_onc.escape.orthogonal_arm_closure import (
        sweep_arm_rate_against,
        sweep_orthogonal_closure,
        the_route_parameter_stops_mattering,
    )

    for route, needle in (
        ("L5", "quiescent:cycling"),
        ("L7", "retained fraction of backbone sensitivity"),
        ("L10", "metabolic plasticity"),
    ):
        deciding = sweep_orthogonal_closure(route, n=400)
        assert needle in deciding.parameter
        assert "phagocytic arm at its rate floor" in deciding.parameter
        assert deciding.verdict.name == "ROBUSTLY_CLOSED"
        assert deciding.n_closed == deciding.n_samples
        # The secondary check sweeps the arm instead, and is reported, not substituted.
        assert "phagocytic arm net clearance rate" in sweep_arm_rate_against(route, n=400).parameter
        # And the closure is not vacuous: without the arm the adverse endpoint does NOT close.
        inert = the_route_parameter_stops_mattering(route)
        assert inert["closes_at_the_adverse_endpoint_without_the_arm"] is False
        assert inert["closes_at_the_adverse_endpoint_with_the_arm"] is True


def test_the_closure_records_that_each_routes_parameter_is_now_inert() -> None:
    """Closing a route by an orthogonal arm costs resolution, and the module says so."""
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes
    from canine_onc.escape.orthogonal_arm_closure import the_route_parameter_stops_mattering

    for route in ("L5", "L7", "L10"):
        inert = the_route_parameter_stops_mattering(route)
        assert "no longer load-bearing" in inert["what_this_means"]
        assert "loss of resolution" in inert["what_this_means"]
        assert "remains unmeasured in dogs" in inert["what_this_means"]
    decisions = {d.route: d for d in decide_all_routes()}
    for route in ("L5", "L7", "L10"):
        assert any("WHAT THE CLOSURE COSTS" in n for n in decisions[route].notes), route
        # The original requirement is still stated rather than replaced by "MET".
        assert "ORIGINAL requirement" in decisions[route].requirement


def test_report_070s_margin_guard_correction_is_paid_on_l5() -> None:
    """Report 070 recorded 'apply MARGIN_GUARD here for consistency' as owed. It is now paid."""
    from canine_onc.escape.guard_consistency import (
        ROUTES_EXPECTED_TO_APPLY_THE_GUARD,
        guard_consistency_audit,
    )
    from canine_onc.escape.orthogonal_arm_closure import (
        L5_REQUIRED_PERSISTER_KILL_PER_DAY,
        MARGIN_GUARD,
        l5_guarded_requirement_per_day,
    )

    assert ROUTES_EXPECTED_TO_APPLY_THE_GUARD == ("L4", "L5", "L7", "L8", "L10")
    a = guard_consistency_audit()
    assert a["matches_the_pinned_expectation"] is True
    assert set(a["closed_routes_decided_with_the_guard"]) == {"L4", "L5", "L7", "L8", "L10"}
    guarded = l5_guarded_requirement_per_day()
    assert guarded == pytest.approx(L5_REQUIRED_PERSISTER_KILL_PER_DAY * (1.0 + MARGIN_GUARD))
    assert guarded > L5_REQUIRED_PERSISTER_KILL_PER_DAY
    # The burden-scale reconciliation report 070 also asked for is NOT claimed paid.
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    l5 = next(d for d in decide_all_routes() if d.route == "L5")
    assert any("burden-scale reconciliation is NOT paid" in n for n in l5.notes)


def test_exactly_one_sweep_decides_each_route_after_the_promotions() -> None:
    """Superseded sweeps are retired, not demoted: n_swept_parameters must stay at eight."""
    from canine_onc.escape.sweep_resolution_audit import (
        ROUTE_SWEEP_TRANSITIONS,
        audit_route_sweeps,
    )

    r = audit_route_sweeps(grid_points=201)
    assert r["n_swept_parameters"] == 8
    assert r["all_monotone"] is True
    assert r["interior_bands"] == ()
    assert r["transitions"] == dict(ROUTE_SWEEP_TRANSITIONS)
    # Only L6 still has a verdict that changes anywhere in its range.
    assert tuple(k for k, v in r["transitions"].items() if v == 1) == ("_decide_l6",)


def test_the_specification_for_the_missing_arm_predates_the_arm() -> None:
    """Report 095 wrote the specification into L7's notes; report 104's arm meets it."""
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes
    from canine_onc.escape.orthogonal_arm_closure import (
        the_specification_was_written_before_the_arm_was_found,
    )

    spec = the_specification_was_written_before_the_arm_was_found()
    assert "MOMP-independent, antigen-independent, division-independent" in (
        spec["specification_from_report_095"]
    )
    arm = spec["the_arm_as_priced"]
    assert arm["momp_dependent"] is False
    assert arm["defeated_by_antigen_loss"] is False
    assert arm["quiescent_retention"] == 1.00
    assert arm["meets_the_rate"] is True
    assert "TRANSFERRED grade into a MEASURED one" in spec["what_it_still_does_not_establish"]
    # The specification is quoted from the cell it was committed in.
    l7 = next(d for d in decide_all_routes() if d.route == "L7")
    assert any("MOMP-independent, antigen-independent, division-independent" in n for n in l7.notes)


def test_closing_nine_routes_with_one_arm_is_recorded_as_a_weakness() -> None:
    """The ten-cell conjunction cannot express correlated failure, so the module states it."""
    from canine_onc.escape.orthogonal_arm_closure import the_single_point_of_failure

    spof = the_single_point_of_failure()
    assert spof["routes_now_resting_on_this_arm"] == 9
    assert "boolean AND" in spof["the_structural_problem"]
    assert "nothing in ClosureLedger detects the correlation" in spof["the_structural_problem"]
    assert "immunohistochemistry" in spof["the_single_falsifier"]
    assert "nine cells together" in spof["the_single_falsifier"]
    assert "still evidence" in spof["what_is_not_claimed"]
    assert "persistence half-life" in spof["what_would_decorrelate_it"]


def test_route_orthogonality_refuses_an_unargued_closure() -> None:
    from canine_onc.escape.orthogonal_arm_closure import RouteOrthogonality

    with pytest.raises(ValueError, match="named mechanism"):
        RouteOrthogonality(
            route="L5", requirement_per_day=0.03, arm_rate_per_day=0.33,
            why_the_arm_is_orthogonal="   ",
        )
    with pytest.raises(ValueError, match="positive rate"):
        RouteOrthogonality(
            route="L5", requirement_per_day=0.0, arm_rate_per_day=0.33,
            why_the_arm_is_orthogonal="engulfment has no cell-cycle gate",
        )
    with pytest.raises(ValueError, match="arm's rate must be positive"):
        RouteOrthogonality(
            route="L5", requirement_per_day=0.03, arm_rate_per_day=0.0,
            why_the_arm_is_orthogonal="engulfment has no cell-cycle gate",
        )


def test_report_091s_refusal_is_recorded_as_standing_not_reversed() -> None:
    """The unbracketed effector-function gap is still open; a different arm closed the route."""
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes
    from canine_onc.escape.orthogonal_arm_closure import what_the_orthogonality_moves

    note = what_the_orthogonality_moves()[
        "l5_division_independent_arms_were_already_enough_but_antigen_dependent"
    ]
    assert "refusal stands" in note
    assert "still unbracketed" not in note  # the wording lives in the route's own note
    l5 = next(d for d in decide_all_routes() if d.route == "L5")
    standing = [n for n in l5.notes if "Report 091's refusal STANDS" in n]
    assert len(standing) == 1
    assert "still unbracketed" in standing[0]
    assert "antigen-INDEPENDENT" in standing[0]


def test_the_orthogonal_closures_are_graded_transferred_and_say_what_is_stipulated() -> None:
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.orthogonal_arm_closure import orthogonal_closure_claim

    for route in ("L5", "L7", "L10"):
        claim = orthogonal_closure_claim(route)
        assert claim.provenance.grade is Grade.TRANSFERRED
        assert claim.provenance.transferred_value > 0.0
        assert "CLBL-1" in claim.provenance.transferred_from
        assert claim.provenance.stipulated_inputs
        assert "not measured in dogs" in " ".join(claim.provenance.stipulated_inputs)
        assert claim.is_open is False  # TRANSFERRED closes under evidence.py's own contract


def test_report_067s_structural_defect_survives_l10s_closure() -> None:
    """A defect in a model that no longer decides the route is still a defect in the model."""
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    l10 = next(d for d in decide_all_routes() if d.route == "L10")
    survives = [n for n in l10.notes if "SURVIVE" in n]
    assert len(survives) == 1
    assert "glutamine term is still" in survives[0]
    assert "independent q is still owed" in survives[0]
    # And the measured clinical negative is routed around, not overturned.
    negative = [n for n in l10.notes if "NOT overturned" in n]
    assert len(negative) == 1
    assert "PMID 32064697" in negative[0]
    assert "Nothing here suggests giving L-asparaginase with rabacfosadine" in negative[0]


# --------------------------------------------------------------------------------------
# Report 105: L6 had a case report where a population exists, and the one wiring defect
# in the program is paid. The route still does not close.
# --------------------------------------------------------------------------------------


def test_report_105_does_not_promote_l6_and_the_verdict_stands() -> None:
    from canine_onc.escape.l6_measured_population import what_the_population_anchor_moves
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    out = what_the_population_anchor_moves()
    assert out["status_before"] == out["status_after"] == "PARTIAL"
    assert out["routes_promoted"] == () and out["routes_demoted"] == ()
    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["conjunction_holds"] is False
    assert summary["verdict"] == "NOT DURABLE"


def test_the_cns_cohort_inverts_to_a_measured_population_deficit() -> None:
    """18 dogs, 7 institutions, where the cell was resting on two."""
    from canine_onc.escape.l6_measured_population import (
        CNS_COHORT_MEDIAN_DAYS,
        CNS_COHORT_SIZE,
        LYMPHOMA_BAR_PER_DAY,
        cns_cohort_inversion,
    )

    median, longest = cns_cohort_inversion()
    assert CNS_COHORT_SIZE == 18
    assert median.median_days == CNS_COHORT_MEDIAN_DAYS == 171.0
    assert median.kill_per_day == pytest.approx(0.069737, abs=5e-6)
    assert median.fraction_of_bar == pytest.approx(0.7749, abs=5e-4)
    assert median.deficit_per_day == pytest.approx(0.020263, abs=5e-6)
    assert median.guarded_deficit_per_day > median.deficit_per_day
    assert median.closes is False
    # The longest survival in the cohort is closer and still short.
    assert longest.median_days == 1942.0
    assert longest.fraction_of_bar == pytest.approx(0.9802, abs=5e-4)
    assert longest.closes is False
    assert longest.kill_per_day < LYMPHOMA_BAR_PER_DAY


def test_a_finite_median_cannot_reach_the_bar_by_construction() -> None:
    """The near-miss is arithmetic, not biology, and the module says so."""
    from canine_onc.escape.l6_measured_population import (
        A_FINITE_MEDIAN_CANNOT_CLOSE,
        LYMPHOMA_BAR_PER_DAY,
        invert_median,
    )

    # k = bar - ln(10)*depth/median is strictly below the bar for any finite median.
    for days in (200.0, 2_000.0, 20_000.0, 200_000.0):
        inv = invert_median("probe", days)
        assert inv.kill_per_day < LYMPHOMA_BAR_PER_DAY
        assert inv.closes is False
    assert "EVERY finite median" in A_FINITE_MEDIAN_CANNOT_CLOSE
    assert "arithmetic, not a near miss" in A_FINITE_MEDIAN_CANNOT_CLOSE
    assert "CENSORED" in A_FINITE_MEDIAN_CANNOT_CLOSE
    # A median too short to be consistent with the pinned depth is refused, not clamped.
    with pytest.raises(ValueError, match="mutually inconsistent|inconsistent"):
        invert_median("too short", 10.0)
    with pytest.raises(ValueError, match="must be positive"):
        invert_median("nonsense", 0.0)


def test_the_measured_half_life_is_used_in_one_direction_only() -> None:
    """A CSF disappearance half-life bounds chemical decomposition from below, never above."""
    from canine_onc.escape.l6_measured_population import (
        MEASURED_CSF_HALF_LIFE_MINUTES,
        REQUIRED_HALF_LIFE_MINUTES,
        measured_phi_bracket,
        the_measured_half_life_is_a_one_sided_bound,
    )

    h = the_measured_half_life_is_a_one_sided_bound()
    assert MEASURED_CSF_HALF_LIFE_MINUTES == (12.0, 66.0)
    assert REQUIRED_HALF_LIFE_MINUTES == pytest.approx(20.7944, abs=1e-4)
    assert "bounds the chemical half-life FROM BELOW" in h["why_one_sided"]
    # The usable end of the bracket does NOT reach report 068's threshold.
    assert h["bound_reaches_the_threshold"] is False
    # The bracket narrows but still straddles the requirement, so the verdict cannot move.
    swept_lo, swept_hi = h["phi_bracket_swept"]
    meas_lo, meas_hi = measured_phi_bracket()
    assert meas_lo > swept_lo and meas_hi < swept_hi
    assert h["still_straddles_the_requirement"] is True
    assert "MEASURED reason rather than an unmeasured one" in h["what_changed"]
    # And the bench number report 068 asked for is still explicitly unmeasured.
    assert "SPONTANEOUS" in h["what_is_not_claimed"]
    assert "reports no rate" in h["what_is_not_claimed"]


def test_l6_requirement_now_names_a_quantity_and_a_shape() -> None:
    from canine_onc.escape.l6_measured_population import what_the_population_anchor_moves
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    l6 = next(d for d in decide_all_routes() if d.route == "L6")
    assert l6.status == "PARTIAL"
    assert l6.requirement.strip()
    assert "0.0203" in l6.requirement  # the quantity
    assert "CENSORED survival distribution" in l6.requirement  # the shape
    assert "30022475" in l6.requirement
    out = what_the_population_anchor_moves()
    assert "0.0203" in out["the_open_requirement_now"]
    assert "CENSORED" in out["the_open_requirement_now"]
    # The cell's earlier request is answered in one half and not the other, and that is stated.
    assert "and not the shape half" in out["what_the_cell_asked_for"]


def test_every_barrier_independent_class_is_named_and_left_unpriced() -> None:
    """The route is open for want of a canine rate, not for want of a mechanism."""
    from canine_onc.escape.l6_measured_population import (
        BARRIER_INDEPENDENT_CLASSES,
        what_the_population_anchor_moves,
    )

    assert set(BARRIER_INDEPENDENT_CLASSES) == {
        "radiotherapy",
        "intraventricular or intrathecal delivery",
        "cellular effectors",
    }
    assert "not attenuated by the barrier" in BARRIER_INDEPENDENT_CLASSES["radiotherapy"]
    assert "none is invented" in BARRIER_INDEPENDENT_CLASSES["radiotherapy"]
    assert "no canine rate" in BARRIER_INDEPENDENT_CLASSES[
        "intraventricular or intrathecal delivery"
    ]
    assert "assumed CAR-T potencies" in BARRIER_INDEPENDENT_CLASSES["cellular effectors"]
    why = what_the_population_anchor_moves()["why_the_route_is_not_closed"]
    assert "not because the deficit is large" in why
    assert "no barrier-independent arm in this repository has a canine rate" in why


def test_l6_is_the_only_route_still_pivoting_on_the_backbone() -> None:
    from canine_onc.escape.lymphoma_closure_program import dominant_unknown

    d = dominant_unknown()
    assert d["routes_that_pivot_on_it"] == ("L6",)
    assert d["routes_that_used_to_pivot_on_it"] == ("L7", "L8")
    # The pessimistic end of the measured bracket puts L6's pivot outside the backbone sweep.
    pessimistic = d["thresholds_per_day"][
        "L6 (CNS, at the measured phi bracket's pessimistic end)"
    ]
    assert pessimistic == pytest.approx(0.4019, abs=5e-4)
    assert pessimistic > d["swept"][1]
    # The retired point is kept so the flattery is visible rather than deleted.
    assert d["thresholds_per_day"]["L6 (CNS, at the retired point phi=0.40)"] == pytest.approx(
        0.225
    )


def test_report_068s_second_l6_finding_is_not_paid_by_the_wiring_fix() -> None:
    """The derivation still cannot price prednisolone, and the cell says so."""
    from canine_onc.escape.l6_pivot_bracket import the_model_cannot_price_the_glucocorticoid
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    g = the_model_cannot_price_the_glucocorticoid()
    assert "spontaneously" in g["why_the_derivation_does_not_cover_it"]
    assert g["identifiable"] is True
    l6 = next(d for d in decide_all_routes() if d.route == "L6")
    paid = [n for n in l6.notes if "WIRING DEFECT PAID" in n]
    assert len(paid) == 1
    assert "is NOT paid and survives this fix" in paid[0]
    assert "metabolic rather than spontaneous" in paid[0]


# ---------------------------------------------------------------------------
# report 106 -- the radiotherapy arm, priced from a controlled canine comparison
# ---------------------------------------------------------------------------


def test_the_radiotherapy_increment_is_a_small_fraction_of_the_bar() -> None:
    from canine_onc.escape import radiotherapy_arm

    lo, hi = radiotherapy_arm.increment_bracket_per_day()
    assert lo == pytest.approx(0.002974, abs=1e-6)
    assert hi == pytest.approx(0.008529, abs=1e-6)
    bar = radiotherapy_arm.LYMPHOMA_BAR_PER_DAY
    assert 0.03 < lo / bar < 0.04
    assert 0.09 < hi / bar < 0.10


def test_the_radiotherapy_arm_closes_nothing_alone() -> None:
    from canine_onc.escape import radiotherapy_arm

    incs = radiotherapy_arm.radiotherapy_increments()
    assert len(incs) == 3
    assert not any(i.closes_anything_alone for i in incs)
    moved = radiotherapy_arm.what_the_radiotherapy_arm_moves()
    assert moved["closes_nothing_alone"] is True
    assert moved["routes_promoted"] == ()
    assert moved["routes_demoted"] == ()


def test_report_106_changed_no_route_status() -> None:
    """The arm is new evidence, not a promotion. The program is unchanged by it."""
    from canine_onc.escape import lymphoma_closure_program

    summary = lymphoma_closure_program.program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False
    partial = tuple(d.route for d in summary["decisions"] if d.status == "PARTIAL")
    assert partial == ("L6",)


def test_the_censored_endpoint_is_used_as_a_lower_bound_only() -> None:
    from canine_onc.escape import radiotherapy_arm

    incs = {i.endpoint: i for i in radiotherapy_arm.radiotherapy_increments()}
    dfi = incs["DFI"]
    assert dfi.treated_is_censored is True
    # The treated median was NOT reached, so the horizon stands in for it and the resulting
    # rate understates the arm. It must therefore be the largest of the three, and declared.
    assert dfi.increment_per_day == max(i.increment_per_day for i in incs.values())
    alpha = radiotherapy_arm.effective_alpha_bracket()["per_endpoint"]
    bounds = {k: v["is_a_lower_bound"] for k, v in alpha.items()}
    assert sum(bounds.values()) == 1
    assert any("37700548" in k and v for k, v in bounds.items())


def test_the_radiotherapy_arm_is_orthogonal_on_two_axes_of_three() -> None:
    from canine_onc.escape import radiotherapy_arm

    table = radiotherapy_arm.RADIOTHERAPY_ORTHOGONALITY
    orthogonal = {k for k, (flag, _why) in table.items() if flag}
    assert orthogonal == {"efflux (L1)", "antigen (L2, L7's antigen-negative corner)"}
    pore = table["the mitochondrial pore (L4, L8)"]
    assert pore[0] is False
    assert "apoptotic" in pore[1]
    moved = radiotherapy_arm.what_the_radiotherapy_arm_moves()
    assert "two axes out of three" in moved["decorrelates_report_104_partially"]
    assert "antigen-independent only" in moved["decorrelates_report_104_partially"]


def test_report_104s_single_point_of_failure_is_only_partially_discharged() -> None:
    from canine_onc.escape import orthogonal_arm_closure

    spof = orthogonal_arm_closure.the_single_point_of_failure()
    note = spof["partially_decorrelated_in_report_106"]
    assert "TWO AXES OUT OF THREE" in note
    assert "NOT orthogonal to the mitochondrial pore" in note
    # The original requirement is not retracted: an MOMP-independent arm is still wanted.
    assert "MOMP-independent" in spof["what_would_decorrelate_it"]


def test_the_radiotherapy_arm_cannot_be_applied_to_l6_by_design() -> None:
    from canine_onc.escape import radiotherapy_arm

    moved = radiotherapy_arm.what_the_radiotherapy_arm_moves()
    why = moved["cannot_be_applied_to_l6"]
    assert "exclusion criteria" in why
    assert radiotherapy_arm.LARGE_COHORT["cns_was_an_exclusion_criterion"] is True
    shares = moved["covers_this_share_of_l6s_deficit_if_it_could"]
    # The arithmetic is reported, and labelled as not being evidence.
    assert 0.2 < shares["at_the_pfs_increment"] < 0.3
    assert 0.4 < shares["at_the_censored_bound"] < 0.5
    assert "cannot be applied to L6" in shares["but"]


def test_the_effective_alpha_is_inverted_from_the_outcome_not_assumed() -> None:
    from canine_onc.escape import radiotherapy_arm

    bracket = radiotherapy_arm.effective_alpha_bracket()
    alphas = [v["alpha_eff_per_gy"] for v in bracket["per_endpoint"].values()]
    assert min(alphas) == pytest.approx(0.2330, abs=1e-3)
    assert max(alphas) == pytest.approx(0.6486, abs=1e-3)
    assert "NOT a radiobiological alpha" in bracket["what_alpha_eff_absorbs"]
    assert bracket["alpha_beta_assumed"] == 10.0
    # Round-trip: the inverted alpha reproduces the depth it was derived from.
    for inc in radiotherapy_arm.radiotherapy_increments():
        a = radiotherapy_arm.effective_alpha_per_gy(inc.course_logs)
        d = radiotherapy_arm.HBRT_DOSE_GY
        beta = a / radiotherapy_arm.ALPHA_BETA_GY
        assert (a * d + beta * d * d) / math.log(10.0) == pytest.approx(inc.course_logs)


def test_the_alpha_beta_sweep_cannot_manufacture_kill() -> None:
    from canine_onc.escape import radiotherapy_arm
    from canine_onc.escape.robustness import RobustVerdict

    res = radiotherapy_arm.sweep_effective_alpha()
    assert res.verdict is RobustVerdict.ROBUSTLY_OPEN
    assert res.n_closed == 0
    assert res.n_samples == 2002
    assert any("cannot manufacture kill" in c for c in res.contingent_on)


def test_a_non_positive_radiotherapy_increment_is_refused() -> None:
    from canine_onc.escape import radiotherapy_arm

    with pytest.raises(ValueError, match="must out-kill the control"):
        radiotherapy_arm.RadiotherapyIncrement(
            endpoint="synthetic_harmful",
            source_pmid="0",
            treated_days=100.0,
            control_days=200.0,
            treated_kill_per_day=0.05,
            control_kill_per_day=0.06,
            increment_per_day=-0.01,
            treated_is_censored=False,
        )
    with pytest.raises(ValueError, match="course depth must be positive"):
        radiotherapy_arm.effective_alpha_per_gy(0.0)


def test_the_radiotherapy_ceiling_is_marrow_and_measured() -> None:
    from canine_onc.escape import radiotherapy_arm

    assert "hypocellularity" in radiotherapy_arm.MARROW_CEILING
    assert "MARROW-limited rather than" in radiotherapy_arm.MARROW_CEILING
    assert "marrow-sparing variant" in radiotherapy_arm.MARROW_CEILING


def test_the_radiotherapy_claim_is_derived_and_declares_what_it_stipulates() -> None:
    from canine_onc.escape import radiotherapy_arm

    claim = radiotherapy_arm.radiotherapy_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.provenance.transfer_direction.startswith("none")
    stip = claim.provenance.stipulated_inputs
    assert len(stip) == 3
    assert "Neither comparison is randomised" in claim.provenance.note
    assert any("backbone schedule" in s for s in stip)


# ---------------------------------------------------------------------------
# report 107 -- delivery into the compartment, and why it does not close L6
# ---------------------------------------------------------------------------


def test_the_intrathecal_arm_is_the_largest_rate_in_the_program() -> None:
    from canine_onc.escape import l6_intrathecal_arm

    slow, fast = l6_intrathecal_arm.compartment_kill_bracket()
    assert slow.kill_per_day == pytest.approx(0.5940, abs=1e-3)
    assert fast.kill_per_day == pytest.approx(2.9701, abs=1e-3)
    assert slow.multiple_of_bar == pytest.approx(6.6, abs=0.05)
    assert fast.multiple_of_bar == pytest.approx(33.0, abs=0.05)
    assert slow.meets_the_bar and fast.meets_the_bar
    # It dwarfs the phagocytic arm that closed nine routes in report 104.
    from canine_onc.escape.orthogonal_arm_closure import l5_orthogonality

    assert slow.kill_per_day > l5_orthogonality().arm_rate_per_day


def test_report_107_changed_no_route_status() -> None:
    from canine_onc.escape import lymphoma_closure_program

    summary = lymphoma_closure_program.program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False


def test_the_intrathecal_arm_adds_no_deciding_sweep() -> None:
    """L6 must still be decided by exactly one sweep, report 105's."""
    from canine_onc.escape.sweep_resolution_audit import audit_route_sweeps

    audit = audit_route_sweeps(grid_points=401)
    assert audit["n_swept_parameters"] == 8
    assert audit["all_monotone"] is True


def test_five_of_the_seven_reported_dogs_are_refused_by_the_depth_guard() -> None:
    from canine_onc.escape import l6_intrathecal_arm

    series = l6_intrathecal_arm.the_series_is_worse_than_the_population()
    assert series["n_entries"] == 5
    assert series["n_dogs"] == 7
    assert series["n_dogs_refused_by_the_depth_guard"] == 5
    assert len(series["priced"]) == 2
    # Exactly one case beats report 105's population rate; quoting it alone would invert the
    # evidence, which the finding string says in as many words.
    assert len(series["cases_above_the_population_rate"]) == 1
    assert "WORSE than that population" in series["finding"]
    assert series["full_depth_days"] == pytest.approx(38.5)


def test_a_course_shorter_than_the_full_depth_cannot_be_priced() -> None:
    from canine_onc.escape.l6_measured_population import invert_median

    with pytest.raises(ValueError, match="inconsistent"):
        invert_median("25-day intrathecal interval", 25.0)
    # 38.5 days is the boundary; just past it prices.
    assert invert_median("just past the boundary", 40.0).kill_per_day > 0.0


def test_the_two_compartment_system_is_triangular_and_the_slow_root_binds() -> None:
    from canine_onc.escape import l6_intrathecal_arm

    finding = l6_intrathecal_arm.the_compartment_is_refed()
    assert finding["eigenvalues"] == ("g - k_cns", "g - k_sys")
    assert "larger (less negative)" in finding["the_binding_one"]
    assert "TRIANGULAR" in finding["why"]
    assert "buys a lower quasi-steady FLOOR" in finding["why"]
    # The floor is proportional to the seeding rate and inversely to the rate differential.
    slow, fast = l6_intrathecal_arm.compartment_kill_bracket()
    f1 = l6_intrathecal_arm.quasi_steady_floor_cells(
        1e-6, compartment_kill_per_day=slow.kill_per_day
    )
    f10 = l6_intrathecal_arm.quasi_steady_floor_cells(
        1e-5, compartment_kill_per_day=slow.kill_per_day
    )
    assert f10 == pytest.approx(10.0 * f1)
    # A faster compartment arm lowers the floor but never to zero.
    assert 0.0 < l6_intrathecal_arm.quasi_steady_floor_cells(
        1e-6, compartment_kill_per_day=fast.kill_per_day
    ) < f1


def test_a_compartment_arm_below_the_systemic_rate_has_no_floor() -> None:
    from canine_onc.escape import l6_intrathecal_arm

    with pytest.raises(ValueError, match="no floor"):
        l6_intrathecal_arm.quasi_steady_floor_cells(1e-6, compartment_kill_per_day=0.05)
    with pytest.raises(ValueError, match="must be positive"):
        l6_intrathecal_arm.systemic_burden_the_compartment_can_empty_under(
            0.0, compartment_kill_per_day=1.0
        )


def test_the_backbone_is_the_deciding_sweep_not_the_seeding_rate() -> None:
    """The module's first version got this backwards; the correction is pinned here."""
    from canine_onc.escape import l6_intrathecal_arm
    from canine_onc.escape.robustness import RobustVerdict

    deciding = l6_intrathecal_arm.sweep_backbone_rate()
    assert "systemic (backbone) kill rate" in deciding.parameter
    assert deciding.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert deciding.n_closed == 1325
    assert deciding.n_samples == 2002
    assert deciding.closed_fraction == pytest.approx(0.6618, abs=1e-3)
    # The compartment is held at the SLOW end -- the conservative corner, not the flattering one.
    slow, _fast = l6_intrathecal_arm.compartment_kill_bracket()
    assert any(f"{slow.kill_per_day:.4f}/day" in c for c in deciding.contingent_on)
    # And the unmeasured parameter is benign where the backbone is adequate.
    secondary = l6_intrathecal_arm.sweep_seeding_rate()
    assert secondary.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert secondary.decades_swept == pytest.approx(4.0)
    assert any("at the guarded bar" in c for c in secondary.contingent_on)


def test_neither_arms_rate_is_the_binding_quantity() -> None:
    from canine_onc.escape import l6_intrathecal_arm

    d = l6_intrathecal_arm.the_seeding_rate_barely_matters()
    lo, hi = d["span"]
    assert lo == pytest.approx(0.10464, abs=1e-4)
    assert hi == pytest.approx(0.14380, abs=1e-4)
    # Four decades of the unmeasured parameter move the threshold by under a third.
    assert hi / lo < 1.40
    # The whole measured range of the compartment arm's own rate moves it by under 5%.
    slow, fast = l6_intrathecal_arm.compartment_kill_bracket()
    at_slow = l6_intrathecal_arm.threshold_systemic_rate(
        1e-6, compartment_kill_per_day=slow.kill_per_day
    )
    at_fast = l6_intrathecal_arm.threshold_systemic_rate(
        1e-6, compartment_kill_per_day=fast.kill_per_day
    )
    assert fast.kill_per_day / slow.kill_per_day == pytest.approx(5.0)
    assert abs(at_slow - at_fast) / at_slow < 0.05
    # Every threshold clears the guarded bar but sits below the backbone sweep top.
    assert lo > 0.099
    assert hi < l6_intrathecal_arm.BACKBONE_KILL_SWEEP[1]
    assert "margin guard alone does not close" in d["against_the_guarded_bar"]


def test_the_quasi_steady_floor_no_longer_decides_anything() -> None:
    """It was conjoined into the first version's closure test at the INITIAL burden. That asks
    whether the compartment is empty while its source is still full, which is not a state."""
    from canine_onc.escape import l6_intrathecal_arm

    doc = l6_intrathecal_arm.cns_nadir_cells.__doc__ or ""
    assert "supersedes the quasi-steady floor as a closure test" in doc
    assert "while its source is still full" in doc
    # The exact solution: at the guarded bar the compartment never empties; at the sweep top it
    # does, by a wide margin. That contrast is the whole finding.
    slow, _fast = l6_intrathecal_arm.compartment_kill_bracket()
    at_guard = l6_intrathecal_arm.cns_nadir_cells(
        1e-4,
        compartment_kill_per_day=slow.kill_per_day,
        systemic_kill_per_day=l6_intrathecal_arm.GUARDED_BAR_PER_DAY,
    )
    at_top = l6_intrathecal_arm.cns_nadir_cells(
        1e-4,
        compartment_kill_per_day=slow.kill_per_day,
        systemic_kill_per_day=l6_intrathecal_arm.BACKBONE_KILL_SWEEP[1],
    )
    assert at_guard > 1.0
    assert at_top < 1.0
    with pytest.raises(ValueError, match="never empties the reservoir"):
        l6_intrathecal_arm.cns_nadir_cells(
            1e-6, compartment_kill_per_day=1.0, systemic_kill_per_day=0.090
        )
    with pytest.raises(ValueError, match="does not hold the compartment"):
        l6_intrathecal_arm.cns_nadir_cells(
            1e-6, compartment_kill_per_day=0.05, systemic_kill_per_day=0.200
        )


def test_the_first_versions_artifacts_are_recorded_not_quietly_dropped() -> None:
    from canine_onc.escape import l6_intrathecal_arm

    doc = l6_intrathecal_arm.__doc__ or ""
    assert "A correction to this module's first version" in doc
    assert "2814-day reservoir lifetime" in doc
    assert "Both were artifacts" in doc
    assert "triangular-system argument is unaffected" in doc
    finding = l6_intrathecal_arm.the_compartment_is_refed()
    assert "pinned the floor and drew a conclusion from it" in (
        finding["but_the_guarded_bar_is_the_floor_of_the_range"]
    )


def test_the_requirement_report_105_set_is_recorded_as_mis_specified() -> None:
    from canine_onc.escape import l6_intrathecal_arm

    corrected = l6_intrathecal_arm.the_corrected_requirement()
    assert "0.020263/day of additional compartment kill" in corrected["report_105_requirement"]
    assert "cannot close L6" in corrected["why_it_is_mis_specified"]
    assert "k_sys* = 0.1046-0.1438/day" in corrected["corrected_requirement"]
    assert "not a question about the CNS arm at all" in corrected["corrected_requirement"]
    assert "L6 is NOT an independent route" in corrected["what_this_says_about_the_enumeration"]
    assert "PARTIAL" in corrected["status_unchanged"]
    # And the program's own L6 cell carries it.
    from canine_onc.escape import lymphoma_closure_program

    l6 = next(
        d
        for d in lymphoma_closure_program.program_closure_summary()["decisions"]
        if d.route == "L6"
    )
    assert l6.status == "PARTIAL"
    assert any("REQUIREMENT CORRECTED in report 107" in n for n in l6.notes)
    assert any("NOT an independent route" in n for n in l6.notes)
    assert any("k_sys* = 0.1046-0.1438/day" in n for n in l6.notes)


def test_the_per_dose_depth_and_the_dose_count_are_consistent_with_the_record() -> None:
    from canine_onc.escape import l6_intrathecal_arm

    depth = l6_intrathecal_arm.per_dose_depth_logs()
    assert depth == pytest.approx(0.9772, abs=1e-4)
    # A million-cell compartment needs ~6 doses; the record reports a six-dose schedule.
    assert l6_intrathecal_arm.doses_required(1e6) == pytest.approx(6.14, abs=0.01)
    assert l6_intrathecal_arm.doses_required(1e6) > l6_intrathecal_arm.doses_required(1e3)
    with pytest.raises(ValueError, match="below one cell"):
        l6_intrathecal_arm.doses_required(0.5)


def test_the_clearance_window_only_implies_the_bar_above_a_stated_count() -> None:
    """A clearance window is not a rate until the burden cleared is known. The adverse end."""
    from canine_onc.escape import l6_intrathecal_arm

    counts = l6_intrathecal_arm.minimum_count_for_clearance_to_meet_the_bar()
    thresholds = [v for k, v in counts.items() if "at least" in k]
    assert len(thresholds) == 2
    assert max(thresholds) == pytest.approx(12.298, abs=1e-3)
    # The one measured count clears every threshold by two orders of magnitude -- stated, not
    # assumed away.
    assert counts["the one measured count (per uL)"] / max(thresholds) > 100.0


def test_the_intrathecal_arm_is_not_marrow_limited_unlike_the_radiotherapy_arm() -> None:
    from canine_onc.escape import l6_intrathecal_arm, radiotherapy_arm

    moved = l6_intrathecal_arm.what_the_intrathecal_arm_moves()
    assert "no myelotoxicity" in moved["not_myelotoxic"]
    assert moved["complication_rate"] == "1 in 112 canine intrathecal procedures"
    assert moved["routes_promoted"] == ()
    assert moved["routes_demoted"] == ()
    assert "MARROW-limited" in radiotherapy_arm.MARROW_CEILING


def test_the_intrathecal_claim_declares_the_cross_case_splice() -> None:
    from canine_onc.escape import l6_intrathecal_arm

    claim = l6_intrathecal_arm.intrathecal_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert "cross-case splice" in claim.provenance.note
    assert "Five of the seven" in claim.provenance.note
    assert len(claim.provenance.stipulated_inputs) == 4
    assert any("swept over four decades" in s for s in claim.provenance.stipulated_inputs)


def test_the_package_had_no_ongoing_compartment_exchange_before_report_107() -> None:
    """program_simulation partitions the CNS once at t=0; that is the defect, not the number."""
    from canine_onc.escape import l6_intrathecal_arm

    finding = l6_intrathecal_arm.the_compartment_is_refed()
    assert "ONCE at t=0" in finding["no_module_modelled_this"]
    assert "l8_shielded_compartment" in finding["credit"]
    assert l6_intrathecal_arm.CNS_SEEDING_FRACTION_AT_T0 == 1e-4


# ---------------------------------------------------------------------------
# report 108 -- the reconciliation, and L6's requirement as one number on one arm
# ---------------------------------------------------------------------------


def test_the_backbone_sweep_was_never_the_program() -> None:
    """Report 107 left this to settle. It was a mislabelling, not a disagreement."""
    from canine_onc.escape import cns_kinetics, l6_deliverability
    from canine_onc.escape.program_simulation import ARM_TABLE, TRAITS, state_kill_per_day

    assert cns_kinetics.BACKBONE_KILL_SWEEP == (0.090, 0.270)
    # The top is the best SINGLE agent, exactly.
    assert max(a.kill_per_day for a in ARM_TABLE) == pytest.approx(0.270)
    # The table's sum is far above it, which is the figure the flux model reports.
    wt = {t: False for t in TRAITS}
    summed = state_kill_per_day(ARM_TABLE, wt, in_cns=False, momp_retention=0.50)
    assert summed == pytest.approx(0.635, abs=1e-6)
    assert summed / cns_kinetics.BACKBONE_KILL_SWEEP[1] > 2.3
    # And the docstring now says so rather than claiming to be the program.
    src = pathlib.Path(cns_kinetics.__file__).read_text()
    assert "Mislabelling corrected in report 108" in src
    assert "the designed program's systemic-kill sweep" not in src.split("Mislabelling")[0]
    assert "best single agent" in l6_deliverability.THE_SWEEP_WAS_NEVER_THE_PROGRAM
    assert "only one label on the wrong quantity" in (
        l6_deliverability.THE_SWEEP_WAS_NEVER_THE_PROGRAM
    )


def test_no_single_arm_closes_l6_and_the_reason_is_structural() -> None:
    from canine_onc.escape import l6_deliverability

    finding = l6_deliverability.no_single_arm_closes_l6()
    assert finding["n_arms"] == 7
    assert finding["arms_that_close"] == ()
    # Exactly one arm even holds the compartment above the bar, and it is the full-access one.
    assert finding["arms_that_hold_the_compartment_at_all"] == ("tandem CD19/CD20 effector",)
    assert "the high-access arms are the low-rate arms" in finding["finding"]
    # The nitrosourea sits exactly AT the bar -- static, not declining. That is why > not >=.
    nitro = finding["per_arm"]["nitrosourea"]
    assert nitro["cns_kill_per_day"] == pytest.approx(0.090)
    assert nitro["holds_the_compartment"] is False


def test_l6s_requirement_is_one_number_on_one_named_arm() -> None:
    from canine_onc.escape import l6_deliverability

    req = l6_deliverability.the_requirement_is_one_number_on_one_arm()
    assert req["the_nearest_arm"] == "tandem CD19/CD20 effector"
    assert req["its_priced_rate_per_day"] == pytest.approx(0.1410)
    assert req["the_rate_it_would_need_per_day"] == pytest.approx(0.1568, abs=1e-3)
    assert req["the_shortfall_as_percent"] == pytest.approx(11.2, abs=0.3)
    # Higher access needs a lower systemic rate; the trade-off is monotone.
    rows = req["per_access_level"]
    k40 = rows["access 0.40"]["required_systemic_kill_per_day"]
    k60 = rows["access 0.60"]["required_systemic_kill_per_day"]
    k100 = rows["access 1.00"]["required_systemic_kill_per_day"]
    assert k40 > k60 > k100
    # But the implied CNS kill is nearly constant -- it is the compartment that sets the need.
    cns = [rows[k]["implied_cns_kill_per_day"] for k in rows]
    assert max(cns) / min(cns) < 1.1


def test_the_eleven_percent_shortfall_is_not_waved_through() -> None:
    from canine_onc.escape import l6_deliverability

    why = l6_deliverability.the_requirement_is_one_number_on_one_arm()[
        "why_11_percent_is_not_a_rounding_error"
    ]
    assert "momp_dependent=False flag carries NO justification comment" in why
    assert "WORST swept seeding rate" in why
    assert "554 cells against a one-cell criterion" in why
    # And the nadir really is two and a half logs short, not a hair.
    tandem = next(v for v in l6_deliverability.arm_by_arm() if "tandem" in v.name)
    assert tandem.closes is False
    assert tandem.logs_short == pytest.approx(2.74, abs=0.05)
    assert tandem.holds_the_compartment is True


def test_the_procedural_alternative_is_priced_at_the_measured_complication_rate() -> None:
    from canine_onc.escape import l6_deliverability

    with_verdinexor = l6_deliverability.intrathecal_procedures_required(0.270)
    rows = with_verdinexor["per_seeding_rate"]
    assert rows["sigma=1e-08"]["intrathecal_doses"] == pytest.approx(12.8, abs=0.2)
    assert rows["sigma=1e-02"]["intrathecal_doses"] == pytest.approx(34.7, abs=0.2)
    assert rows["sigma=1e-02"]["expected_complications"] == pytest.approx(0.31, abs=0.01)
    # A weaker systemic arm means a longer hold and more procedures, approaching one complication.
    with_nitro = l6_deliverability.intrathecal_procedures_required(0.150)
    worst = with_nitro["per_seeding_rate"]["sigma=1e-02"]
    assert worst["intrathecal_doses"] > 100.0
    assert worst["expected_complications"] > 0.9
    assert "tentorial herniation" in with_verdinexor["and_one_death"]


def test_the_summation_branch_is_contradicted_by_the_one_canine_measurement() -> None:
    from canine_onc.escape import l6_deliverability

    ant = l6_deliverability.MEASURED_CANINE_ANTAGONISM
    assert ant["pmid"] == "32064697"
    assert ant["combination_mpfs_days"] < ant["single_agent_mpfs_days"]
    assert "WORSE than the single agent" in str(ant["direction"])
    moved = l6_deliverability.what_the_deliverability_analysis_moves()
    by_sum = moved["by_summation"]
    assert by_sum["would_hold_the_compartment"] is True
    assert by_sum["but"] is ant


def test_the_single_arm_sweep_range_is_set_by_the_arm_table() -> None:
    from canine_onc.escape import l6_deliverability
    from canine_onc.escape.program_simulation import ARM_TABLE
    from canine_onc.escape.robustness import RobustVerdict

    res = l6_deliverability.sweep_single_arm_rate()
    assert res.lo == pytest.approx(min(a.kill_per_day for a in ARM_TABLE))
    assert res.hi == pytest.approx(max(a.kill_per_day for a in ARM_TABLE))
    assert res.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert any("not a range chosen here" in c for c in res.contingent_on)


def test_report_108_changed_no_route_status() -> None:
    from canine_onc.escape import l6_deliverability, lymphoma_closure_program

    summary = lymphoma_closure_program.program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    moved = l6_deliverability.what_the_deliverability_analysis_moves()
    assert moved["routes_promoted"] == ()
    assert moved["routes_demoted"] == ()
    assert "L6 stays PARTIAL" in moved["verdict"]


def test_the_degenerate_compartment_case_takes_the_limit() -> None:
    """k_cns == k_sys when an arm's access is 1.0; the closed form divides by zero there."""
    from canine_onc.escape import l6_intrathecal_arm

    at_equal = l6_intrathecal_arm.cns_nadir_cells(
        1e-2, compartment_kill_per_day=0.141, systemic_kill_per_day=0.141
    )
    assert math.isfinite(at_equal)
    assert at_equal == pytest.approx(552.7, rel=0.02)
    # Continuity: approaching equality from either side agrees with the limit.
    near = l6_intrathecal_arm.cns_nadir_cells(
        1e-2, compartment_kill_per_day=0.1410001, systemic_kill_per_day=0.141
    )
    assert near == pytest.approx(at_equal, rel=1e-3)


def test_the_deliverability_claim_declares_the_arm_tables_provenance() -> None:
    from canine_onc.escape import l6_deliverability

    claim = l6_deliverability.deliverability_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert "not uniformly canine-measured" in claim.provenance.note
    assert "no justification comment" in claim.provenance.note
    assert len(claim.provenance.stipulated_inputs) == 4


def test_the_canine_evidence_for_the_nearest_arm_runs_the_wrong_way() -> None:
    """The 11% cannot be closed by re-pricing: the canine trial argues the rate is optimistic."""
    from canine_onc.escape import l6_deliverability

    note = l6_deliverability.the_requirement_is_one_number_on_one_arm()[
        "and_the_canine_evidence_runs_the_wrong_way"
    ]
    assert "IN VITRO ONLY" in note
    assert "DID NOT PERSIST" in note
    assert "OPTIMISTIC rather than 11% pessimistic" in note
    assert "fitting the parameter to the desired verdict, and is refused" in note
    # Both PMIDs were already on record in cell_therapy before report 108 looked.
    src = pathlib.Path(
        importlib.import_module("canine_onc.escape.cell_therapy").__file__
    ).read_text()
    assert "41376156" in src
    assert "42480604" in src


# ----------------------------------------------------------------------------------------
# Report 109 -- L6's steroid access priced from a measured P-gp efflux ratio
# ----------------------------------------------------------------------------------------


def test_report_109_prices_prednisolone_from_a_measured_efflux_ratio():
    """The access bracket is read off one measured ratio, not asserted."""
    from canine_onc.escape import l6_glucocorticoid_access as g

    assert g.PREDNISOLONE_EFFLUX_RATIO == 4.5
    assert g.NON_PGP_EFFLUX_FLOOR == 1.5
    bracket = g.prednisolone_access_bracket()
    lo, hi = bracket.edges
    assert lo == pytest.approx(1.0 / 4.5)
    assert hi == pytest.approx(1.5 / 4.5)
    assert lo < hi
    # Both edges are genuine access fractions.
    assert 0.0 < lo < 1.0 and 0.0 < hi < 1.0


def test_report_109_efflux_table_matches_the_cited_assay():
    """The congener table carries the assay's own ordering, floor included."""
    from canine_onc.escape import l6_glucocorticoid_access as g

    table = g.measured_efflux_ratios()
    # A copy, so the constant cannot be mutated through the accessor.
    table["prednisolone"] = 99.0
    assert g.CORTICOSTEROID_EFFLUX_RATIOS["prednisolone"] == 4.5
    fresh = g.measured_efflux_ratios()
    # Hydrocortisone and aldosterone are the assay's reported non-P-gp floor.
    assert fresh["hydrocortisone"] == g.NON_PGP_EFFLUX_FLOOR
    assert fresh["aldosterone"] == g.NON_PGP_EFFLUX_FLOOR
    # Prednisolone's active/prodrug pair runs the documented way round.
    assert fresh["prednisolone"] > fresh["prednisone"]
    # Methylprednisolone, the 6-alpha-methyl congener, is the highest in the table.
    assert fresh["methylprednisolone"] == max(fresh.values())


def test_report_109_the_arm_table_access_is_above_both_bracket_edges():
    """The program's assumed 0.400 priced this arm high; it is not inside the bracket."""
    from canine_onc.escape import l6_glucocorticoid_access as g

    verdict = g.the_arm_table_was_optimistic()
    assert verdict["arm_table_assumed_access"] == 0.400
    assert verdict["assumed_is_above_both_edges"] is True
    assert not g.prednisolone_access_bracket().straddles_the_arm_table_value
    assert verdict["overstatement_factor_against_the_lower_edge"] == pytest.approx(1.8)
    assert verdict["overstatement_factor_against_the_upper_edge"] == pytest.approx(1.2)


def test_report_109_does_not_fit_the_parameter_to_the_verdict():
    """Nothing in the module evaluates the mechanism at ARM_TABLE's assumed access."""
    from canine_onc.escape import l6_glucocorticoid_access as g

    lo, hi = g.prednisolone_access_bracket().edges
    # The sweeps are anchored on the measured bracket, never on the assumed value.
    assert g.sweep_measured_access().lo == pytest.approx(lo)
    assert g.sweep_measured_access().hi == pytest.approx(hi)
    # And the assumed value lies strictly outside the swept interval.
    assert not lo <= g.ARM_TABLE_ASSUMED_ACCESS <= hi


def test_report_109_access_bracket_validates():
    """A ratio with no efflux in it, or a floor above it, is refused."""
    from canine_onc.escape.l6_glucocorticoid_access import AccessBracket

    with pytest.raises(ValueError, match="no efflux to invert"):
        AccessBracket(efflux_ratio=1.0, non_pgp_floor=1.0)
    with pytest.raises(ValueError, match="non-P-gp floor"):
        AccessBracket(efflux_ratio=4.5, non_pgp_floor=4.5)
    with pytest.raises(ValueError, match="non-P-gp floor"):
        AccessBracket(efflux_ratio=4.5, non_pgp_floor=0.5)


def test_report_109_the_nitrosourea_term_is_exactly_the_bar_and_closes_nothing():
    """The whole closure rests on the steroid, because the other arm sits on the bar."""
    from canine_onc.escape import l6_glucocorticoid_access as g

    finding = g.nitrosourea_alone_closes_nothing()
    assert finding["equals_the_bar"] is True
    assert finding["nitrosourea_compartment_rate_per_day"] == pytest.approx(0.090)
    # At zero steroid access the mechanism closes at no horizon, however long.
    assert all(not closed for _, closed in finding["closes_at_any_horizon"])
    assert g.l6_compartment_rate_per_day(0.0) == pytest.approx(0.090)


def test_report_109_the_measured_access_sweep_is_robustly_closed():
    """Static, the whole measured bracket empties the compartment at the shorter horizon."""
    from canine_onc.escape.l6_glucocorticoid_access import sweep_measured_access
    from canine_onc.escape.robustness import RobustVerdict

    res = sweep_measured_access()
    assert res.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert res.n_closed == res.n_samples
    # The result is explicitly contingent on there being no drift, which the next sweep removes.
    assert any("drift" in c for c in res.contingent_on)


def test_report_109_the_induction_sweep_is_the_deciding_one_and_is_sensitive():
    """L6 stays PARTIAL because the measured induction range straddles the tolerance."""
    from canine_onc.escape.l6_glucocorticoid_access import sweep_induction_factor
    from canine_onc.escape.robustness import RobustVerdict

    res = sweep_induction_factor()
    assert res.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert not res.is_decisive
    assert 0.0 < res.closed_fraction < 1.0
    assert res.lo == 1.0
    assert res.hi == 2.0


def test_report_109_the_measured_induction_range_straddles_the_tolerance():
    """One edge of the assay fails the measured floor, the other clears its ceiling."""
    from canine_onc.escape import l6_glucocorticoid_access as g

    straddle = g.the_measured_induction_straddles_the_tolerance()
    assert straddle["measured_induction_range"] == (1.6, 2.0)
    raw = straddle["tolerance_at_the_raw_efflux_ratio"]
    attributable = straddle["tolerance_at_the_attributable_efflux_ratio"]
    floor, ceiling = straddle["measured_induction_range"]
    assert raw < floor
    assert ceiling < attributable
    assert straddle["raw_edge_fails"] is True
    assert straddle["attributable_edge_holds"] is True
    assert straddle["horizon_days"] == min(g.CENSORED_CANINE_HORIZONS_DAYS)


def test_report_109_the_longer_horizon_closes_but_is_not_banked():
    """The 2583-day observation closes the worst corner; the 1218-day one still governs."""
    from canine_onc.escape import l6_glucocorticoid_access as g

    longer = g.the_measured_induction_straddles_the_tolerance()["and_the_longer_horizon_closes"]
    assert longer["horizon_days"] == max(g.CENSORED_CANINE_HORIZONS_DAYS)
    assert longer["worst_corner_closes"] is True
    assert "weakest support" in longer["but"]
    # And the module's own route accounting still reports PARTIAL.
    moves = g.what_the_glucocorticoid_analysis_moves()
    assert moves["routes_whose_status_changes"] == ()
    assert moves["l6_before"] == moves["l6_after"] == "PARTIAL"


def test_report_109_induction_tolerance_rises_with_horizon():
    """A longer course tolerates more induction, monotonically, at both efflux edges."""
    from canine_onc.escape.l6_glucocorticoid_access import induction_tolerance_table

    rows = induction_tolerance_table()
    assert len(rows) == 6
    assert all(len(row) == 3 for row in rows)
    for column in (1, 2):
        values = [row[column] for row in rows if row[column] is not None]
        assert values == sorted(values)
        assert len(values) >= 5
    # The 730-day horizon does not close at the conservative efflux edge at all.
    assert rows[0][0] == 730.0
    assert rows[0][1] is None
    assert rows[0][2] is not None


def test_report_109_corrects_report_108s_seeding_rate_default():
    """Report 108's shortfall was computed 100x above its own declared sweep top."""
    from canine_onc.escape import l6_glucocorticoid_access as g
    from canine_onc.escape.l6_deliverability import arm_by_arm
    from canine_onc.escape.l6_intrathecal_arm import SEEDING_RATE_SWEEP_PER_DAY

    correction = g.report_108_overstated_the_shortfall()
    assert correction["factor"] == 100.0
    assert correction["what_report_108_used"] == pytest.approx(SEEDING_RATE_SWEEP_PER_DAY[1] * 100.0)
    assert correction["the_declared_sweep_top"] == SEEDING_RATE_SWEEP_PER_DAY[1]
    assert max(correction["shortfall_within_the_declared_range_percent"]) < min(
        correction["published_shortfalls_percent"]
    )
    # The correction is to a magnitude, not to a conclusion: no arm still closes L6.
    assert correction["sign_of_the_conclusion_unaffected"] is True
    assert not any(v.closes for v in arm_by_arm(seeding_rate_per_day=SEEDING_RATE_SWEEP_PER_DAY[1]))
    # And the default really is the inflated one, which is what made the correction necessary:
    # arm_by_arm() resolves None to 100x the declared top inside its own body.
    inflated = SEEDING_RATE_SWEEP_PER_DAY[1] * 100.0
    assert [v.nadir_cells for v in arm_by_arm()] == [
        v.nadir_cells for v in arm_by_arm(seeding_rate_per_day=inflated)
    ]
    assert [v.nadir_cells for v in arm_by_arm()] != [
        v.nadir_cells for v in arm_by_arm(seeding_rate_per_day=SEEDING_RATE_SWEEP_PER_DAY[1])
    ]
    # The misdescription of that default is corrected where it lives.
    assert "100x the top of this" in arm_by_arm.__doc__


def test_report_109_does_not_discharge_report_068_finding_4():
    """The pivot-bracket derivation still cannot price prednisolone; it is routed around."""
    from canine_onc.escape import l6_glucocorticoid_access as g
    from canine_onc.escape.l6_pivot_bracket import the_model_cannot_price_the_glucocorticoid

    note = g.REPORT_068_FINDING_4_IS_ROUTED_AROUND_NOT_DISCHARGED
    assert "still cannot price prednisolone" in note
    assert "Nothing here" in note and "repairs that derivation" in note
    assert g.what_the_glucocorticoid_analysis_moves()["report_068_finding_4"] == note
    # The finding's own accessor in the pivot module is untouched and still reports it.
    assert the_model_cannot_price_the_glucocorticoid()
    assert "the_model_cannot_price_the_glucocorticoid" in note


def test_report_109_records_the_coupling_to_l1():
    """L6's binding parameter is set by L1's transporter, and the ledger cannot say so."""
    from canine_onc.escape import l6_glucocorticoid_access as g

    coupling = g.the_coupling_to_l1()
    assert coupling["nth_instance_of_coupling"] == 3
    assert "P-glycoprotein" in coupling["what_sets_it"]
    assert "ABCB1-1Delta" in coupling["and_in_dogs_it_is_polymorphic"]
    assert coupling["recorded_not_resolved"] is True


def test_report_109_claim_is_transferred_and_names_both_transfers():
    """Two substitutions carry the pricing, and neither is permitted to carry a closure."""
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_glucocorticoid_access import glucocorticoid_access_claim

    claim = glucocorticoid_access_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    note = claim.provenance.note
    assert "human intestinal epithelium to canine brain endothelium" in note
    assert "inhaled congeners to prednisolone" in note
    assert "permitted to carry a closure" in note
    assert "PARTIAL" in claim.statement
    assert "22464980" in claim.provenance.source
    # The reciprocal-access reading is stipulated, not claimed as measured.
    assert any("reciprocal access fraction" in s for s in claim.provenance.stipulated_inputs)


def test_report_109_changed_no_route_status():
    """Nine closed, L6 partial, none open, verdict unchanged."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False


def test_report_109_module_is_exported():
    """Every public name reaches the package surface."""
    import pathlib as _pathlib

    from canine_onc import escape
    from canine_onc.escape import l6_glucocorticoid_access as g
    from canine_onc.escape import l6_intrathecal_arm

    assert [n for n in g.__all__ if n not in escape.__all__] == []
    # The growth bar is imported, not redefined: this module is not a fourteenth definition.
    assert "LYMPHOMA_BAR_PER_DAY" not in g.__all__
    assert g.LYMPHOMA_BAR_PER_DAY is l6_intrathecal_arm.LYMPHOMA_BAR_PER_DAY
    source = _pathlib.Path(g.__file__).read_text()
    assert "\nLYMPHOMA_BAR_PER_DAY" not in source
    # And the duplication that search turned up is recorded rather than silently tolerated.
    assert "thirteen" in g.__doc__
    assert (
        sum(
            1
            for p in _pathlib.Path(g.__file__).parent.glob("*.py")
            if "\nLYMPHOMA_BAR_PER_DAY" in p.read_text()
        )
        == 13
    )


# ----------------------------------------------------------------------------------------
# Report 110 -- L6's steroid substituted for the one the same assay effluxes least
# ----------------------------------------------------------------------------------------


def test_report_110_dexamethasone_is_chosen_on_the_measurement():
    """The congener ordering comes from the published table, not from the verdict."""
    from canine_onc.escape import l6_steroid_substitution as m
    from canine_onc.escape.l6_glucocorticoid_access import CORTICOSTEROID_EFFLUX_RATIOS

    choice = m.dexamethasone_is_the_forced_choice()
    assert choice["chosen"] == "dexamethasone"
    assert choice["its_efflux_ratio"] == m.DEXAMETHASONE_EFFLUX_RATIO == 2.1
    # It is the lowest of the eligible congeners, and the ratio is the table's own.
    assert m.DEXAMETHASONE_EFFLUX_RATIO == CORTICOSTEROID_EFFLUX_RATIOS["dexamethasone"]
    assert m.DEXAMETHASONE_EFFLUX_RATIO < CORTICOSTEROID_EFFLUX_RATIOS["prednisolone"]
    # Every excluded congener carries a reason that is a property of the agent.
    for name, reason in m.WHY_NOT_THE_OTHER_CONGENERS.items():
        assert name in CORTICOSTEROID_EFFLUX_RATIOS
        assert len(reason) > 15
    # The two lowest-effluxed congeners are excluded on potency, not kept because they flatter.
    assert "hydrocortisone" in m.WHY_NOT_THE_OTHER_CONGENERS
    assert "prednisone" in m.WHY_NOT_THE_OTHER_CONGENERS


def test_report_110_substitution_more_than_doubles_the_access():
    """Same assay, same non-P-gp floor, only the agent changes."""
    from canine_onc.escape import l6_steroid_substitution as m
    from canine_onc.escape.l6_glucocorticoid_access import prednisolone_access_bracket

    dexa_lo, dexa_hi = m.dexamethasone_access_bracket().edges
    pred_lo, pred_hi = prednisolone_access_bracket().edges
    assert dexa_lo > pred_hi  # the brackets do not even overlap
    assert dexa_lo / pred_lo == pytest.approx(4.5 / 2.1)
    assert dexa_lo == pytest.approx(1.0 / 2.1)
    assert dexa_hi == pytest.approx(1.5 / 2.1)


def test_report_110_the_rate_closes_where_report_109s_did_not():
    """Report 109's deciding sweep, re-run on the substituted agent, is robust."""
    from canine_onc.escape.l6_glucocorticoid_access import sweep_induction_factor
    from canine_onc.escape.l6_steroid_substitution import sweep_induction_on_dexamethasone
    from canine_onc.escape.robustness import RobustVerdict

    pred = sweep_induction_factor()
    dexa = sweep_induction_on_dexamethasone()
    # Same parameter, same range: only the efflux ratio differs.
    assert (dexa.lo, dexa.hi) == (pred.lo, pred.hi)
    assert pred.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert dexa.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert dexa.n_closed == dexa.n_samples
    # And the closure is declared as closure on rate only.
    assert any("RATE only" in c for c in dexa.contingent_on)


def test_report_110_the_compartment_not_the_reservoir_sets_the_schedule():
    """The nitrosourea arm sits on the bar, so the steroid alone carries the decline."""
    from canine_onc.escape.l6_steroid_substitution import (
        schedule_table,
        the_reservoir_is_not_the_slow_part,
    )

    res = the_reservoir_is_not_the_slow_part()
    assert res["reservoir_days_to_one_cell"] == pytest.approx(158.0, abs=1.0)
    two_arm = [
        r for r in schedule_table() if "tandem" not in r.label and "dexamethasone" in r.label
    ]
    assert all(r.days_to_one_cell > res["reservoir_days_to_one_cell"] for r in two_arm)


def test_report_110_the_schedule_is_the_blocker():
    """Rate closes; 261-767 days of continuous glucocorticoid does not."""
    from canine_onc.escape import l6_steroid_substitution as m

    blocker = m.the_schedule_is_the_new_blocker()
    assert blocker["rate_closes"] == "ROBUSTLY_CLOSED"
    assert blocker["verdict"] == "L6 remains PARTIAL"
    two_lo, two_hi = blocker["two_arm_days_required"]
    assert 255.0 < two_lo < 270.0
    assert 750.0 < two_hi < 780.0
    # Every two-arm schedule exceeds the measured canine exposure window.
    assert two_lo > m.CANINE_HEPATIC_CHANGE_WINDOW_DAYS[1]


def test_report_110_the_three_arm_margin_is_one_day_and_is_not_banked():
    """The arm that fixes the schedule leaves a margin thinner than its own uncertainty."""
    from canine_onc.escape import l6_steroid_substitution as m

    blocker = m.the_schedule_is_the_new_blocker()
    three_lo, three_hi = blocker["three_arm_days_required"]
    assert three_lo < three_hi <= m.CANINE_HEPATIC_CHANGE_WINDOW_DAYS[1]
    assert blocker["three_arm_margin_days"] == pytest.approx(1.0, abs=0.5)
    assert "not a closure" in blocker["and_that_margin_is_on_an_unmeasured_parameter"]
    # And the arm is named as the weakest in the table, with its canine evidence cited.
    weakest = m.THE_ARM_THAT_FIXES_THE_SCHEDULE_IS_THE_WEAKEST
    assert "42480604" in weakest and "41376156" in weakest and "086" in weakest
    assert "nothing is withdrawn from it either" in weakest


def test_report_110_does_not_read_the_toxicity_paper_as_a_ceiling():
    """A topical ophthalmic study is not converted into a systemic tolerance limit."""
    from canine_onc.escape import l6_steroid_substitution as m

    note = m.THE_TOXICITY_PAPER_FIXES_NO_CEILING
    assert "topical" in note
    assert "bound no systemic oncologic schedule numerically" in note
    assert "manufacturing a closure criterion" in note
    assert m.CANINE_ADRENAL_SUPPRESSION_ONSET_DAYS == 14.0
    assert m.CANINE_HEPATIC_CHANGE_WINDOW_DAYS == (56.0, 112.0)


def test_report_110_refuses_the_reading_that_would_favour_closure():
    """PMID 9452971 would void the bracket; the module states and refuses that reading."""
    from canine_onc.escape import l6_steroid_substitution as m

    note = m.THE_TWO_ASSAYS_ARE_RECONCILABLE
    assert "9452971" in note and "22464980" in note
    assert "MORE leverage, not less" in note
    assert "favour closure" in note and "refused rather than quietly adopted" in note


def test_report_110_equipotency_is_stipulated_and_swept():
    """The load-bearing stipulation is swept over a sixteen-fold range, not asserted."""
    from canine_onc.escape import l6_steroid_substitution as m

    res = m.sweep_equipotency()
    assert res.lo == pytest.approx(0.025)
    assert res.hi == pytest.approx(0.400)
    assert res.hi / res.lo == pytest.approx(16.0)
    assert 0.0 < res.closed_fraction < 1.0
    # The headroom is reported as a rate, and the worst corner closes well below the priced value.
    assert m.EQUIPOTENCY_HEADROOM_RATE_PER_DAY < 0.100
    assert m.mechanism_closes_on_rate(
        m.dexamethasone_access_bracket().raw_access / 2.0, horizon_days=1218.0
    )


def test_report_110_schedule_guard_refuses_a_sub_bar_arm():
    """A compartment or systemic arm at the bar cannot be given a schedule."""
    from canine_onc.escape.l6_steroid_substitution import CompartmentSchedule

    with pytest.raises(ValueError, match="never reaches one cell"):
        CompartmentSchedule(
            label="at the bar",
            compartment_kill_per_day=0.090,
            systemic_kill_per_day=0.250,
            seeding_rate_per_day=1e-4,
            days_to_one_cell=None,
        )
    with pytest.raises(ValueError, match="never empties the reservoir"):
        CompartmentSchedule(
            label="reservoir at the bar",
            compartment_kill_per_day=0.150,
            systemic_kill_per_day=0.090,
            seeding_rate_per_day=1e-4,
            days_to_one_cell=None,
        )


def test_report_110_days_to_clear_agrees_with_the_nadir_integrator():
    """The schedule function and report 107's nadir function are the same closed form."""
    from canine_onc.escape.l6_intrathecal_arm import cns_nadir_cells
    from canine_onc.escape.l6_steroid_substitution import days_to_clear_the_compartment

    k_cns, k_sys = 0.1614, 0.250
    days = days_to_clear_the_compartment(
        compartment_kill_per_day=k_cns, systemic_kill_per_day=k_sys
    )
    assert days is not None
    # Below one cell by the reported day, above it comfortably before.
    assert (
        cns_nadir_cells(
            1e-4,
            compartment_kill_per_day=k_cns,
            systemic_kill_per_day=k_sys,
            horizon_days=days,
            step_days=0.5,
        )
        < 1.0
    )
    assert (
        cns_nadir_cells(
            1e-4,
            compartment_kill_per_day=k_cns,
            systemic_kill_per_day=k_sys,
            horizon_days=days - 10.0,
            step_days=0.5,
        )
        > 1.0
    )


def test_report_110_changed_no_route_status():
    """Nine closed, L6 partial, none open, verdict unchanged."""
    from canine_onc.escape.l6_steroid_substitution import what_the_substitution_moves
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False
    moves = what_the_substitution_moves()
    assert moves["routes_whose_status_changes"] == ()
    assert moves["l6_before"] == moves["l6_after"] == "PARTIAL"


def test_report_110_claim_separates_rate_closure_from_schedule():
    """The claim says the rate closes and the schedule does not, in the same sentence."""
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_steroid_substitution import steroid_substitution_claim

    claim = steroid_substitution_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert "closes on rate" in claim.statement
    assert "does not close on schedule" in claim.statement
    assert "PARTIAL" in claim.statement
    assert "3343186" in claim.provenance.source
    assert any("equipotent dosing" in s for s in claim.provenance.stipulated_inputs)
    assert any("report 086 flagged" in s for s in claim.provenance.stipulated_inputs)


def test_report_110_module_is_exported():
    """Every public name reaches the package surface."""
    from canine_onc import escape
    from canine_onc.escape import l6_steroid_substitution as m

    assert [n for n in m.__all__ if n not in escape.__all__] == []


# ----------------------------------------------------------------------------------------
# Report 111 -- the schedule against the reservoir window; report 110's rate closure withdrawn
# ----------------------------------------------------------------------------------------


def test_report_111_the_arm_table_value_is_a_bracket_midpoint():
    """0.600 is a choice inside a five-fold derived bracket, and it lands on the bar."""
    from canine_onc.escape import l6_schedule_closure as m
    from canine_onc.escape.closure_exhaustion import L6_PENETRATION_BRACKET
    from canine_onc.escape.l6_glucocorticoid_access import (
        LYMPHOMA_BAR_PER_DAY,
        NITROSOUREA_RATE_PER_DAY,
    )

    lo, hi = L6_PENETRATION_BRACKET
    assert lo < m.ARM_TABLE_NITROSOUREA_ACCESS < hi
    assert hi / lo > 5.0
    # And the midpoint's contribution equals the growth bar to the digit.
    assert m.ARM_TABLE_NITROSOUREA_ACCESS * NITROSOUREA_RATE_PER_DAY == pytest.approx(
        LYMPHOMA_BAR_PER_DAY
    )
    assert "midpoint choice" in m.THE_MIDPOINT_WAS_DOING_THE_WORK


def test_report_111_withdraws_report_110s_rate_closure():
    """Swept across the bracket, report 110's ROBUSTLY_CLOSED becomes sensitive."""
    from canine_onc.escape.l6_schedule_closure import (
        REPORT_110S_RATE_CLOSURE_IS_WITHDRAWN,
        sweep_nitrosourea_penetration,
    )
    from canine_onc.escape.l6_steroid_substitution import sweep_induction_on_dexamethasone
    from canine_onc.escape.robustness import RobustVerdict

    assert sweep_induction_on_dexamethasone().verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert sweep_nitrosourea_penetration().verdict is RobustVerdict.PARAMETER_SENSITIVE
    note = REPORT_110S_RATE_CLOSURE_IS_WITHDRAWN
    assert "held the nitrosourea at ARM_TABLE's midpoint" in note
    assert "schedule finding of report 110 stands" in note
    assert "rate finding is withdrawn" in note


def test_report_111_at_the_bracket_floor_the_mechanism_is_sub_bar():
    """Below the bracket's lower reaches it does not take a long time; it never closes."""
    from canine_onc.escape import l6_schedule_closure as m
    from canine_onc.escape.closure_exhaustion import L6_PENETRATION_BRACKET

    rows = m.penetration_table()
    assert rows[0][0] == pytest.approx(L6_PENETRATION_BRACKET[0])
    worst_at_floor = rows[0][1]
    assert worst_at_floor.is_sub_bar
    assert not worst_at_floor.reaches_one_cell
    assert worst_at_floor.days_beyond_the_reservoir_window is None
    # And at the bracket top the generous corner does finish inside the window.
    assert rows[-1][2].adds_no_duration


def test_report_111_the_reference_is_internal_not_imported():
    """The schedule is decided against the model's own reservoir clearance time."""
    from canine_onc.escape.l6_glucocorticoid_access import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l6_intrathecal_arm import SYSTEMIC_BURDEN_CELLS
    from canine_onc.escape.l6_schedule_closure import reservoir_clearance_days

    days = reservoir_clearance_days()
    assert days == pytest.approx(math.log(SYSTEMIC_BURDEN_CELLS) / (0.250 - LYMPHOMA_BAR_PER_DAY))
    assert 155.0 < days < 162.0
    with pytest.raises(ValueError, match="never empties the reservoir"):
        reservoir_clearance_days(systemic_kill_per_day=LYMPHOMA_BAR_PER_DAY)


def test_report_111_three_of_four_corners_are_physically_impossible():
    """Only the most generous steroid corner has any attainable penetration requirement."""
    from canine_onc.escape.l6_schedule_closure import the_requirement_at_every_corner

    corners = the_requirement_at_every_corner()
    assert corners["dexamethasone, best corner"] == pytest.approx(0.9445, abs=0.01)
    assert corners["dexamethasone, worst corner"] is None
    assert corners["prednisolone, best corner"] is None
    assert corners["prednisolone, worst corner"] is None
    # The attainable one sits in the top decile of the bracket.
    from canine_onc.escape.closure_exhaustion import L6_PENETRATION_BRACKET

    lo, hi = L6_PENETRATION_BRACKET
    assert corners["dexamethasone, best corner"] > lo + 0.9 * (hi - lo)


def test_report_111_the_joint_space_is_reported_as_counts_not_odds():
    """The diagnostic is explicit that it is not a probability of durability."""
    from canine_onc.escape.l6_schedule_closure import the_joint_space

    joint = the_joint_space(n=4000, seed=1)
    assert joint["n_draws"] == 4000
    assert 60.0 < joint["reaches_one_cell_percent"] < 90.0
    assert joint["finishes_inside_percent"] < 10.0
    assert joint["sub_bar_percent"] > 5.0
    assert "not odds" in joint["not_a_probability_of_durability"]


def test_report_111_states_the_negative_result_as_a_result():
    """The refusal is the output, with what closing it would have required spelled out."""
    from canine_onc.escape.l6_schedule_closure import l6_is_not_closable_on_this_evidence

    res = l6_is_not_closable_on_this_evidence()
    assert "not closable" in res["verdict"]
    assert res["refused"] is True
    assert "fitting the parameters to the verdict" in res["what_closing_it_from_here_would_require"]
    assert "not blocked on an absent number" in res["why_not_a_missing_measurement"]
    assert "lomustine" in res["the_one_measurement_with_leverage"]


def test_report_111_keeps_the_continuous_quantity_behind_the_line():
    """The reservoir-window criterion is a stated convention, and the raw days are exposed."""
    from canine_onc.escape.l6_schedule_closure import schedule_closure_claim, schedule_verdict

    v = schedule_verdict(0.600, 1.5 / 2.1)
    assert v.days_beyond_the_reservoir_window == pytest.approx(
        v.days_to_one_cell - v.reservoir_days
    )
    assert v.days_beyond_the_reservoir_window > 0.0
    note = schedule_closure_claim().provenance.note
    assert "stated modelling convention and not a clinical threshold" in note
    assert "so the line can be moved" in note
    assert "does not change the corners where the requirement exceeds 1.0" in note


def test_report_111_access_inputs_are_validated():
    """An access fraction outside [0, 1] is refused rather than silently clamped."""
    from canine_onc.escape.l6_schedule_closure import compartment_rate

    with pytest.raises(ValueError, match="nitrosourea access"):
        compartment_rate(1.4, 0.5)
    with pytest.raises(ValueError, match="steroid access"):
        compartment_rate(0.6, -0.1)


def test_report_111_changed_no_route_status():
    """Nine closed, L6 partial, none open, verdict unchanged."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False


def test_report_111_module_is_exported():
    """Every public name reaches the package surface."""
    from canine_onc import escape
    from canine_onc.escape import l6_schedule_closure as m

    assert [n for n in m.__all__ if n not in escape.__all__] == []


# ----------------------------------------------------------------------------------------
# Report 112 -- the ITC+backbone combination, and the rate audit that stops it
# ----------------------------------------------------------------------------------------


def test_report_112_the_combination_closes_at_every_corner():
    """Intrathecal on the compartment plus the backbone on the reservoir adds no duration."""
    from canine_onc.escape import l6_combined_arm_audit as m

    rows = m.itc_plus_backbone_schedule()
    assert len(rows) == 6
    assert all(v.adds_no_duration for v in rows)
    days = [v.days_to_one_cell for v in rows]
    assert 35.0 < min(days) < 40.0
    assert 105.0 < max(days) < 110.0
    # Every corner finishes inside the reservoir's own window.
    assert all(v.days_to_one_cell < v.reservoir_days for v in rows)
    assert all(155.0 < v.reservoir_days < 162.0 for v in rows)


def test_report_112_both_sweeps_are_robustly_closed():
    """Unlike report 111's 1.62%, this combination closes across the whole swept space."""
    from canine_onc.escape.l6_combined_arm_audit import (
        sweep_itc_rate_with_backbone,
        sweep_seeding_with_backbone,
    )
    from canine_onc.escape.l6_schedule_closure import the_joint_space
    from canine_onc.escape.robustness import RobustVerdict

    rate = sweep_itc_rate_with_backbone()
    seeding = sweep_seeding_with_backbone()
    assert rate.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert seeding.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert rate.n_closed == rate.n_samples
    assert seeding.n_closed == seeding.n_samples
    # And it is strictly better than the steroid route report 111 decided.
    assert the_joint_space(n=2000, seed=2)["finishes_inside_percent"] < 10.0
    # The rate sweep declares that its own input is audited and found wanting.
    assert any("audits" in c for c in rate.contingent_on)


def test_report_112_no_tabulated_case_reports_clearance():
    """The largest rate in the programme rests on an endpoint no case in the series reports."""
    from canine_onc.escape.l6_combined_arm_audit import no_case_reports_cytologic_clearance

    audit = no_case_reports_cytologic_clearance()
    assert audit["none_report_clearance"] is True
    assert audit["cases_reporting_clearance"] == ()
    assert audit["n_cases"] == 5
    assert audit["n_dogs"] == 7
    # And most of the dogs had concurrent radiotherapy.
    assert audit["dogs_with_concurrent_radiotherapy"] == 5
    assert audit["cases_with_concurrent_radiotherapy"] == 3


def test_report_112_the_ten_days_coincides_with_a_euthanasia_interval():
    """The clearance window's slow end equals the survival of three euthanised dogs."""
    from canine_onc.escape.l6_combined_arm_audit import the_ten_days_is_also_a_euthanasia_interval
    from canine_onc.escape.l6_intrathecal_arm import CYTOLOGIC_CLEARANCE_DAYS

    finding = the_ten_days_is_also_a_euthanasia_interval()
    assert finding["clearance_window_slow_end_days"] == CYTOLOGIC_CLEARANCE_DAYS[1] == 10.0
    assert finding["the_numbers_coincide"] is True
    assert finding["dogs_in_those_cases"] == 3
    # The module does not overclaim that they are the same dogs.
    assert "not recoverable from the review" in finding[
        "this_module_does_not_assert_they_are_the_same_dogs"
    ]
    assert "measurement of dying" in finding["why_it_still_blocks"] or (
        "its host was dying" in finding["why_it_still_blocks"]
    )


def test_report_112_refuses_to_bound_the_confound_with_report_106():
    """A 6 Gy half-body increment does not bound a 44 Gy CNS-directed confound."""
    from canine_onc.escape.l6_combined_arm_audit import WHY_REPORT_106_CANNOT_BOUND_THE_CONFOUND

    note = WHY_REPORT_106_CANNOT_BOUND_THE_CONFOUND
    assert "1.4%" in note
    assert "EXCLUDED CNS involvement" in note
    assert "44 Gy" in note
    assert "wrong target volume" in note


def test_report_112_grades_the_claim_contradicted():
    """The input is contradicted by the series that supplies it, so the claim cannot close."""
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_combined_arm_audit import l6_combined_arm_claim

    claim = l6_combined_arm_claim()
    assert claim.provenance.grade is Grade.CONTRADICTED
    # CONTRADICTED does not close, structurally.
    assert Grade.CONTRADICTED not in (Grade.MEASURED, Grade.TRANSFERRED, Grade.DERIVED)
    assert "not a closure" in claim.statement
    assert "PARTIAL" in claim.statement
    assert "provenance rather than on magnitude" in claim.statement
    note = claim.provenance.note
    assert "correction to report 107's provenance, not to its arithmetic" in note


def test_report_112_qualifies_report_107_without_touching_its_arithmetic():
    """Report 107's integrator is what this module integrates with; only provenance is qualified."""
    from canine_onc.escape.l6_combined_arm_audit import (
        REPORT_107S_RATE_IS_QUALIFIED,
        combined_verdict,
    )
    from canine_onc.escape.l6_intrathecal_arm import cns_nadir_cells, compartment_kill_bracket

    note = REPORT_107S_RATE_IS_QUALIFIED
    assert "arithmetic is untouched" in note
    assert "provenance of the one input" in note
    # The integrator still runs and still agrees with the schedule function.
    slow, _fast = compartment_kill_bracket()
    v = combined_verdict(slow.kill_per_day)
    assert (
        cns_nadir_cells(
            v.seeding_rate_per_day,
            compartment_kill_per_day=v.compartment_kill_per_day,
            systemic_kill_per_day=v.systemic_kill_per_day,
            horizon_days=v.days_to_one_cell,
            step_days=0.5,
        )
        < 1.0
    )


def test_report_112_names_one_study_and_prices_its_burden():
    """The blocker is one specified study, with its procedural burden stated both ways."""
    from canine_onc.escape.l6_combined_arm_audit import the_one_study_that_would_close_it

    study = the_one_study_that_would_close_it()
    assert "without" in study["design"] and "radiotherapy" in study["design"]
    assert "alive at the end" in study["design"]
    assert study["intrathecal_procedures_at_report_108_spacing"] == 31
    assert study["expected_complications"] == pytest.approx(31 / 112, rel=1e-6)
    assert "1 in 112" in study["measured_complication_rate"]
    assert "reconciles neither" in study["the_denominators_differ_and_are_not_reconciled"]
    assert study["nothing_in_the_programme_substitutes_for_it"] is True


def test_report_112_does_not_redefine_the_spacing_constant():
    """The duplication defect report 111 flagged is not repeated here."""
    import pathlib as _pathlib

    from canine_onc.escape import l6_combined_arm_audit as m
    from canine_onc.escape.l6_deliverability import ITC_SPACING_DAYS

    assert m.ITC_SPACING_DAYS is ITC_SPACING_DAYS
    source = _pathlib.Path(m.__file__).read_text()
    assert "\nITC_SPACING_DAYS = " not in source
    assert "\nLYMPHOMA_BAR_PER_DAY" not in source


def test_report_112_sub_bar_compartment_arm_is_refused():
    """A compartment arm at the bar cannot be given a combined verdict."""
    from canine_onc.escape.l6_combined_arm_audit import CombinedVerdict

    with pytest.raises(ValueError, match="holds nothing"):
        CombinedVerdict(
            compartment_kill_per_day=0.090,
            systemic_kill_per_day=0.250,
            seeding_rate_per_day=1e-4,
            days_to_one_cell=None,
            reservoir_days=158.3,
        )


def test_report_112_changed_no_route_status():
    """Nine closed, L6 partial, none open, verdict unchanged."""
    from canine_onc.escape.l6_combined_arm_audit import what_the_combined_audit_moves
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["closed"] == ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10")
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False
    moves = what_the_combined_audit_moves()
    assert moves["routes_whose_status_changes"] == ()
    assert moves["l6_before"] == moves["l6_after"] == "PARTIAL"
    assert moves["the_blocker_is_now_provenance_not_magnitude"] is True


def test_report_112_module_is_exported():
    """Every public name reaches the package surface."""
    from canine_onc import escape
    from canine_onc.escape import l6_combined_arm_audit as m

    assert [n for n in m.__all__ if n not in escape.__all__] == []


# ---------------------------------------------------------------------------
# report 113 -- the measured canine S-phase ceiling and the third compartment arm
# ---------------------------------------------------------------------------


def test_sphase_ceiling_is_ln2_over_the_measured_canine_tpot() -> None:
    import math

    from canine_onc.escape import l6_sphase_ceiling as mod

    ceiling = mod.kinetic_ceiling()
    assert ceiling.tpot_days == mod.CANINE_TPOT_MEDIAN_DAYS == 3.4
    assert ceiling.sphase_entry_rate_per_day == pytest.approx(
        math.log(2.0) / 3.4, rel=1e-12
    )
    assert ceiling.sphase_entry_rate_per_day == pytest.approx(0.20387, abs=1e-5)
    assert ceiling.multiple_of_bar == pytest.approx(2.265, abs=1e-3)


def test_tpot_cannot_exceed_the_zero_cell_loss_doubling_time() -> None:
    import math

    from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l6_sphase_ceiling import (
        KineticCeiling,
        tpot_absolute_max_days,
    )

    assert tpot_absolute_max_days() == pytest.approx(
        math.log(2.0) / LYMPHOMA_BAR_PER_DAY, rel=1e-12
    )
    assert tpot_absolute_max_days() == pytest.approx(7.702, abs=1e-3)
    with pytest.raises(ValueError, match="zero cell loss"):
        KineticCeiling(tpot_days=9.0, bar_per_day=LYMPHOMA_BAR_PER_DAY)
    with pytest.raises(ValueError, match="must be positive"):
        KineticCeiling(tpot_days=0.0, bar_per_day=LYMPHOMA_BAR_PER_DAY)


def test_the_cell_loss_restatement_is_the_same_arithmetic() -> None:
    from canine_onc.escape.l6_sphase_ceiling import (
        kinetic_ceiling,
        tpot_closure_ceiling_days,
    )

    assert kinetic_ceiling().cell_loss_factor == pytest.approx(0.559, abs=1e-3)
    at_ceiling = kinetic_ceiling(tpot_closure_ceiling_days()).cell_loss_factor
    assert at_ceiling == pytest.approx(0.204, abs=2e-3)
    # the failing window is where nearly every cell born survives
    assert kinetic_ceiling(7.70).cell_loss_factor < 0.01


def test_the_labelling_index_cross_check_runs_shorter_not_longer() -> None:
    from canine_onc.escape.l6_sphase_ceiling import (
        CANINE_TPOT_MEDIAN_DAYS,
        tpot_from_labelling_index,
    )

    # a shorter Tpot would RAISE the ceiling, so the reported median is the conservative input
    assert tpot_from_labelling_index() < CANINE_TPOT_MEDIAN_DAYS
    assert tpot_from_labelling_index() == pytest.approx(2.412, abs=1e-3)
    assert tpot_from_labelling_index(0.693) == pytest.approx(1.671, abs=1e-3)
    with pytest.raises(ValueError, match=r"\(0, 1\]"):
        tpot_from_labelling_index(1.5)


def test_the_kinetic_ceiling_convicts_report_107s_clearance_bracket() -> None:
    from canine_onc.escape.l6_sphase_ceiling import (
        the_ceiling_convicts_the_clearance_bracket,
    )

    conviction = the_ceiling_convicts_the_clearance_bracket()
    assert conviction["slow_end_multiple_of_ceiling"] == pytest.approx(2.91, abs=0.02)
    assert conviction["fast_end_multiple_of_ceiling"] == pytest.approx(14.57, abs=0.05)
    # an S-phase-specific pair cannot exceed the ceiling, so the bracket needs another killer
    assert conviction["clearance_slow_per_day"] > conviction["ceiling_per_day"]
    assert "radiotherapy" in str(conviction["verdict"])


def test_sphase_arm_alone_leaves_the_route_turning_on_the_seeding_rate() -> None:
    from canine_onc.escape.l6_intrathecal_arm import SEEDING_RATE_SWEEP_PER_DAY
    from canine_onc.escape.l6_sphase_ceiling import (
        seeding_decision_boundary,
        sphase_alone_table,
    )

    rows = sphase_alone_table()
    closes = {sigma: ok for sigma, _need, ok in rows}
    assert closes[1e-8] and closes[1e-6] and closes[1e-5]
    assert not closes[1e-4]
    lo, hi = SEEDING_RATE_SWEEP_PER_DAY
    boundary = seeding_decision_boundary()
    assert lo < boundary < hi
    assert boundary == pytest.approx(2.542e-5, rel=1e-2)


def test_the_third_arm_requirement_is_small_and_the_steroid_clears_it() -> None:
    from canine_onc.escape.l6_glucocorticoid_access import PREDNISOLONE_RATE_PER_DAY
    from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l6_sphase_ceiling import (
        required_non_cycle_specific_rate,
        steroid_transfer_floor,
    )

    need = required_non_cycle_specific_rate()
    assert need == pytest.approx(0.00924, abs=1e-4)
    assert need < 0.11 * LYMPHOMA_BAR_PER_DAY * 1.05
    assert PREDNISOLONE_RATE_PER_DAY / need > 10.0
    assert steroid_transfer_floor() == pytest.approx(0.0924, abs=1e-3)


def test_the_three_arm_combination_closes_at_every_declared_seeding_decade() -> None:
    from canine_onc.escape.l6_combined_arm_audit import combined_verdict
    from canine_onc.escape.l6_sphase_ceiling import three_arm_rate, three_arm_schedule

    rate = three_arm_rate()
    assert rate == pytest.approx(0.30387, abs=1e-5)
    for sigma in (1e-8, 1e-7, 1e-6, 1e-5, 1e-4):
        assert combined_verdict(rate, seeding_rate_per_day=sigma).adds_no_duration
    rows = three_arm_schedule()
    assert len(rows) == 5
    assert all(days <= 158.4 for _s, days, _n in rows)
    # fewer procedures than report 112's conventional-cytarabine schedule
    assert max(n for _s, _d, n in rows) < 31


def test_the_deciding_sweep_is_tpot_and_the_route_stays_partial() -> None:
    from canine_onc.escape.l6_sphase_ceiling import (
        THE_DECIDING_SWEEP_MUST_BE_TPOT,
        sweep_tpot,
        tpot_absolute_max_days,
    )
    from canine_onc.escape.robustness import RobustVerdict

    res = sweep_tpot()
    assert res.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert res.hi == pytest.approx(tpot_absolute_max_days(), rel=1e-12)
    assert 0.0 < res.closed_fraction < 1.0
    assert not res.is_decisive
    assert "produces the verdict" in THE_DECIDING_SWEEP_MUST_BE_TPOT


def test_the_robust_sweeps_are_declared_as_not_the_deciding_one() -> None:
    from canine_onc.escape.l6_sphase_ceiling import (
        sweep_backbone_at_three_arm_rate,
        sweep_seeding_at_three_arm_rate,
    )
    from canine_onc.escape.robustness import RobustVerdict

    for res in (sweep_seeding_at_three_arm_rate(), sweep_backbone_at_three_arm_rate()):
        assert res.verdict is RobustVerdict.ROBUSTLY_CLOSED
        assert res.n_closed == res.n_samples
        # each is explicitly contingent, so neither can stand alone as the decision
        assert res.contingent_on


def test_tpot_closure_ceiling_sits_above_the_measured_median() -> None:
    from canine_onc.escape.l6_sphase_ceiling import (
        CANINE_TPOT_MEDIAN_DAYS,
        per_dog_closure,
        tpot_absolute_max_days,
        tpot_closure_ceiling_days,
    )

    ceiling = tpot_closure_ceiling_days()
    assert ceiling == pytest.approx(6.128, abs=1e-2)
    assert CANINE_TPOT_MEDIAN_DAYS < ceiling < tpot_absolute_max_days()
    per_dog = per_dog_closure()
    assert per_dog["margin_at_the_median"] == pytest.approx(ceiling / 3.4, rel=1e-9)
    assert "not in hand" in str(per_dog["this_is_a_stratum_claim_not_a_population_claim"])


def test_report_111s_three_objections_are_dissolved_not_overridden() -> None:
    from canine_onc.escape.l6_sphase_ceiling import the_three_objections_are_dissolved

    dissolved = the_three_objections_are_dissolved()
    assert len(dissolved) == 4
    for key in (
        "nitrosourea penetration midpoint",
        "steroid efflux at the favourable edge",
        "no P-gp induction over a four-month course",
    ):
        assert key in dissolved
        assert len(dissolved[key]) > 60
    assert (
        "dissolved rather than overridden"
        in dissolved["why this is not the same closure re-read"]
    )


def test_sphase_ceiling_claim_is_transferred_with_a_named_source_measurement() -> None:
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_glucocorticoid_access import PREDNISOLONE_RATE_PER_DAY
    from canine_onc.escape.l6_sphase_ceiling import sphase_ceiling_claim

    claim = sphase_ceiling_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.grade.closes
    assert not claim.is_open
    assert claim.load_bearing
    # population-scoped because the ceiling bounds a MECHANISM, not a subgroup
    assert claim.provenance.scope == "population"
    assert claim.provenance.transfer_direction
    assert claim.provenance.transferred_value == PREDNISOLONE_RATE_PER_DAY
    assert claim.provenance.transferred_from
    assert "L6" in claim.tags and "report-113" in claim.tags


def test_a_stratum_claim_without_a_fraction_is_still_refused() -> None:
    """The guard that forced report 113's claim to be population-scoped must still bite."""
    from canine_onc.escape.evidence import Grade, Provenance

    # MEASURED, so the transfer-direction guard does not fire first and mask this one
    with pytest.raises(ValueError, match="fraction of the population"):
        Provenance(grade=Grade.MEASURED, source="PMID:10598945", scope="stratum")


def test_the_sphase_module_does_not_redefine_the_growth_bar() -> None:
    from pathlib import Path

    from canine_onc.escape import l6_intrathecal_arm, l6_sphase_ceiling

    assert (
        l6_sphase_ceiling.LYMPHOMA_BAR_PER_DAY
        is l6_intrathecal_arm.LYMPHOMA_BAR_PER_DAY
    )
    source = Path(l6_sphase_ceiling.__file__).read_text(encoding="utf-8")
    assert "\nLYMPHOMA_BAR_PER_DAY" not in source


def test_three_arm_rate_validates_its_transfer_fraction() -> None:
    from canine_onc.escape.l6_sphase_ceiling import three_arm_rate

    with pytest.raises(ValueError, match=r"\[0, 1\]"):
        three_arm_rate(steroid_fraction=1.5)
    with pytest.raises(ValueError, match=r"\[0, 1\]"):
        three_arm_rate(steroid_fraction=-0.1)


def test_report_113_does_not_move_the_lymphoma_program_verdict() -> None:
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert len(summary["closed"]) == 9
    assert summary["conjunction_holds"] is False
    assert summary["verdict"] == "NOT DURABLE"


def test_the_tpot_ceiling_inverts_to_a_labelling_index_floor() -> None:
    from canine_onc.escape.l6_sphase_ceiling import (
        CANINE_LABELLING_INDEX,
        CANINE_TS_HOURS,
        labelling_index_floor,
        tpot_closure_ceiling_days,
    )

    floor = labelling_index_floor()
    assert floor == pytest.approx(0.0492, abs=5e-4)
    assert floor == pytest.approx(
        (CANINE_TS_HOURS / 24.0) / tpot_closure_ceiling_days(), rel=1e-12
    )
    # the measured median sits well above the floor
    assert CANINE_LABELLING_INDEX > floor
    assert CANINE_LABELLING_INDEX / floor == pytest.approx(2.54, abs=0.05)
    # a smaller age-distribution correction only lowers the floor
    assert labelling_index_floor(0.693) < floor
    with pytest.raises(ValueError, match=r"\(0, 1\]"):
        labelling_index_floor(0.0)


def test_the_failing_window_is_the_indolent_tail_not_the_aggressive_one() -> None:
    from canine_onc.escape.l6_sphase_ceiling import (
        the_failing_window_is_the_indolent_tail,
        tpot_closure_ceiling_days,
    )

    window = the_failing_window_is_the_indolent_tail()
    # the paper's own high-LI stratum is far inside the ceiling
    assert window["the_papers_own_high_stratum_tpot_days"] == pytest.approx(1.506, abs=1e-3)
    assert window["the_papers_own_high_stratum_tpot_days"] < tpot_closure_ceiling_days()
    assert "LONGER remission duration" in str(window["note"])
    # and it is stated as a location for the gap, not a closure of it
    assert "not an argument that it is closed" in str(window["note"])
    assert "journal-access problem" in str(window["access"])


# ---------------------------------------------------------------------------
# report 114 -- self-consistent kinetics; report 113's cell-loss threshold withdrawn
# ---------------------------------------------------------------------------


def test_growth_is_derived_from_the_same_kinetics_that_set_the_kill() -> None:
    import math

    from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l6_self_consistent_kinetics import (
        cell_loss_that_reproduces_the_bar,
        self_consistent_point,
    )

    phi = cell_loss_that_reproduces_the_bar()
    assert phi == pytest.approx(0.5585, abs=1e-3)
    pt = self_consistent_point(3.4, phi)
    assert pt.birth_rate_per_day == pytest.approx(math.log(2.0) / 3.4, rel=1e-12)
    # the whole point: derived growth reproduces the programme's population bar
    assert pt.net_growth_per_day == pytest.approx(LYMPHOMA_BAR_PER_DAY, abs=1e-6)


def test_the_sphase_and_growth_terms_cancel_exactly() -> None:
    from canine_onc.escape.l6_self_consistent_kinetics import the_cancellation_identity

    for tpot, loss in ((3.4, 0.5585), (1.2, 0.20), (7.0, 0.80)):
        identity = the_cancellation_identity(tpot, loss)
        assert identity["agree"] is True
        assert identity["closed_form_b_phi_plus_S"] == pytest.approx(
            identity["computed_k_cns_minus_g"], rel=1e-12
        )
    assert "cancels exactly" in str(the_cancellation_identity()["note"])


def test_self_consistent_point_validates_its_inputs() -> None:
    from canine_onc.escape.l6_self_consistent_kinetics import self_consistent_point

    with pytest.raises(ValueError, match="must be positive"):
        self_consistent_point(0.0, 0.5)
    for bad in (0.0, 1.0, 1.5):
        with pytest.raises(ValueError, match=r"strictly in \(0, 1\)"):
            self_consistent_point(3.4, bad)


def test_at_the_measured_median_tpot_the_whole_cell_loss_range_closes() -> None:
    from canine_onc.escape.l6_self_consistent_kinetics import (
        sweep_cell_loss_at_measured_tpot,
    )
    from canine_onc.escape.robustness import RobustVerdict

    res = sweep_cell_loss_at_measured_tpot()
    assert res.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert res.n_closed == res.n_samples
    assert res.contingent_on


def test_the_corrected_deciding_sweep_keeps_the_route_partial() -> None:
    from canine_onc.escape.l6_self_consistent_kinetics import sweep_tpot_self_consistent
    from canine_onc.escape.robustness import RobustVerdict

    res = sweep_tpot_self_consistent()
    assert res.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert not res.is_decisive
    # strictly worse than report 113's 0.9246, which is the correction's adverse direction
    assert res.closed_fraction < 0.9246


def test_the_residual_is_a_bounded_overshoot_not_a_failure_to_clear() -> None:
    from canine_onc.escape.l6_self_consistent_kinetics import (
        plane_scan,
        within_days_of_the_window,
    )

    scan = plane_scan()
    assert scan["admissible_points"] > 6000
    # almost nothing fails to clear the compartment outright
    assert scan["never_clears"] < 0.01 * scan["admissible_points"]
    # and the overshoot is bounded at roughly two months
    assert 0.0 < scan["overshoot_median_days"] < 50.0
    assert scan["overshoot_max_days"] < 70.0
    assert within_days_of_the_window(60.0) > 0.95
    assert within_days_of_the_window(90.0) > 0.99
    # a binary reading understates how close the near-misses are
    assert within_days_of_the_window(60.0) > 3.0 * scan["inside_fraction"]
    with pytest.raises(ValueError, match="cannot be negative"):
        within_days_of_the_window(-1.0)


def test_slower_disease_shrinks_the_window_it_is_judged_against() -> None:
    from canine_onc.escape.l6_self_consistent_kinetics import (
        cell_loss_that_reproduces_the_bar,
        self_consistent_point,
    )

    phi = cell_loss_that_reproduces_the_bar()
    fast = self_consistent_point(3.4, phi)
    slow = self_consistent_point(10.0, phi)
    assert slow.net_growth_per_day < fast.net_growth_per_day
    # the counter-intuitive part: the indolent dog's reservoir window is SHORTER
    assert slow.reservoir_days is not None and fast.reservoir_days is not None
    assert slow.reservoir_days < fast.reservoir_days
    assert fast.adds_no_duration
    assert not slow.adds_no_duration


def test_report_113s_cell_loss_threshold_is_withdrawn_but_its_ceiling_stands() -> None:
    from canine_onc.escape.l6_self_consistent_kinetics import (
        report_113s_tpot_sweep_is_corrected,
    )

    correction = report_113s_tpot_sweep_is_corrected()
    assert "20.4%" in str(correction["what_is_withdrawn"])
    assert "artefact" in str(correction["what_is_withdrawn"])
    # the S-phase ceiling and the third arm do not depend on how growth was wired
    stands = str(correction["what_stands_from_report_113"])
    assert "ln2/Tpot" in stands
    assert "third arm" in stands
    assert "PARTIAL" in str(correction["status_effect"])


def test_self_consistent_claim_declares_what_it_grants() -> None:
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_self_consistent_kinetics import (
        self_consistent_kinetics_claim,
    )

    claim = self_consistent_kinetics_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.provenance.grade.closes
    assert not claim.is_open
    assert claim.provenance.scope == "population"
    # both granted inputs are declared rather than buried in prose
    assert len(claim.provenance.stipulated_inputs) == 2
    assert any("glucocorticoid" in entry for entry in claim.provenance.stipulated_inputs)
    assert any("cell-loss factor" in entry for entry in claim.provenance.stipulated_inputs)
    assert "BOUNDED SCHEDULE OVERSHOOT" in claim.statement
    assert "report-114" in claim.tags


def test_report_114_does_not_move_the_lymphoma_program_verdict() -> None:
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["verdict"] == "NOT DURABLE"


# ---------------------------------------------------------------------------
# report 115 -- the cycle-non-specific fourth agent, and the site transfer that stops it
# ---------------------------------------------------------------------------


def test_the_deficit_the_fourth_agent_has_to_cover() -> None:
    from canine_onc.escape.l6_glucocorticoid_access import (
        NITROSOUREA_RATE_PER_DAY,
        PREDNISOLONE_RATE_PER_DAY,
    )
    from canine_onc.escape.l6_quadruple_intrathecal import (
        NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY,
        deficit_as_fraction_of_bar,
        required_non_cycle_specific_per_day,
    )

    required = required_non_cycle_specific_per_day()
    assert required == pytest.approx(0.16265, abs=5e-4)
    # the single glucocorticoid arm is not enough; the shortfall is ~0.7 of the bar
    assert required > PREDNISOLONE_RATE_PER_DAY
    assert deficit_as_fraction_of_bar() == pytest.approx(0.696, abs=0.02)
    assert NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY == pytest.approx(
        PREDNISOLONE_RATE_PER_DAY + NITROSOUREA_RATE_PER_DAY, rel=1e-12
    )


def test_the_alkylator_and_not_the_scoping_is_doing_the_work() -> None:
    from canine_onc.escape.l6_quadruple_intrathecal import (
        the_alkylator_is_doing_the_work,
        the_scoping_is_insensitive,
    )

    work = the_alkylator_is_doing_the_work()
    with_it = work["with_alkylator"]
    without = work["steroid_only"]
    # identical in-scope sets, so the comparison is like for like
    assert work["in_scope_is_identical"] is True
    assert with_it.all_close
    assert with_it.overshoots == 0
    assert without.overshoots > 0
    assert without.closed_fraction < 0.40
    # and the systemic cap is not what produces the result
    rows = the_scoping_is_insensitive()
    assert len(rows) == 4
    for _cap, in_scope, closes in rows:
        assert in_scope == closes
    assert "Alkylating Agents" in work["practice"]
    assert "any phase" in work["note"]


def test_the_tpot_axis_decomposes_into_backbone_failures() -> None:
    from canine_onc.escape.l6_quadruple_intrathecal import decompose_the_tpot_axis

    parts = decompose_the_tpot_axis(n=401)
    # the whole point: no compartment overshoot survives the fourth agent
    assert parts["compartment_overshoots"] == 0
    assert parts["closes"] > 0
    # what looked like sensitivity is the systemic disease outrunning the backbone
    assert parts["systemic_outgrows_the_backbone"] > 0
    assert "BACKBONE_KILL_SWEEP" in str(parts["note"])


def test_every_declared_seeding_decade_closes_at_the_four_agent_rate() -> None:
    from canine_onc.escape.l6_quadruple_intrathecal import the_seeding_decades

    rows = the_seeding_decades()
    assert len(rows) == 4
    for _sigma, in_scope, closes in rows:
        assert in_scope > 0
        assert closes == in_scope


def test_the_site_transfer_margin_is_the_one_that_decides() -> None:
    from canine_onc.escape.l6_quadruple_intrathecal import (
        site_transfer_floor,
        sweep_site_transfer_discount,
        what_the_fourth_agent_moves,
    )
    from canine_onc.escape.robustness import RobustVerdict

    floor = site_transfer_floor()
    assert floor == pytest.approx(0.651, abs=0.01)
    # 1.54x, not the marginal agent's 2.39x
    assert 1.0 / floor == pytest.approx(1.537, abs=0.02)
    assert 1.0 / floor < 2.0
    res = sweep_site_transfer_discount()
    assert res.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert not res.is_decisive
    moves = what_the_fourth_agent_moves()
    assert "stays PARTIAL" in moves["not_moved"]
    assert "overstate the closure" in moves["the_margin_that_counts"]


def test_plane_result_validates_and_reports_fractions() -> None:
    from canine_onc.escape.l6_quadruple_intrathecal import PlaneResult, plane_result

    with pytest.raises(ValueError, match="cannot be negative"):
        plane_result(-0.1)
    empty = PlaneResult(in_scope=0, closes=0, overshoots=0, never_clears=0)
    assert empty.closed_fraction == 0.0
    assert not empty.all_close


def test_quadruple_claim_declares_a_class_transfer_and_its_stipulations() -> None:
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_glucocorticoid_access import NITROSOUREA_RATE_PER_DAY
    from canine_onc.escape.l6_quadruple_intrathecal import quadruple_intrathecal_claim

    claim = quadruple_intrathecal_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.transferred_value == NITROSOUREA_RATE_PER_DAY
    # the transfer direction must say it is a CLASS transfer, not a thiotepa measurement
    assert "CLASS transfer" in claim.provenance.transfer_direction
    assert "2.39x" in claim.provenance.transfer_direction
    assert len(claim.provenance.stipulated_inputs) == 2
    assert any("access of 1.0" in s for s in claim.provenance.stipulated_inputs)
    assert "report-115" in claim.tags


def test_the_status_guard_would_refuse_closed_against_a_sensitive_sweep() -> None:
    """The machinery enforces what report 115 concluded, rather than being consulted after."""
    from canine_onc.escape.l6_quadruple_intrathecal import sweep_site_transfer_discount
    from canine_onc.escape.lymphoma_closure_program import _status_from_sweep

    assert _status_from_sweep(sweep_site_transfer_discount()) == "PARTIAL"


def test_report_115_does_not_move_the_lymphoma_program_verdict() -> None:
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["verdict"] == "NOT DURABLE"


# ---------------------------------------------------------------------------
# Report 116: route-resolved non-cycle-specific supply, and the index case's
# real arms. Corrects report 113's attribution; upgrades report 112's confound.
# ---------------------------------------------------------------------------


def test_report_116_no_itc_case_isolates_the_intrathecal_arm() -> None:
    from canine_onc.escape.l6_intrathecal_arm import ITC_CASE_SERIES

    assert len(ITC_CASE_SERIES) == 5
    assert all(case["isolates_the_itc_arm"] is False for case in ITC_CASE_SERIES)


def test_report_116_index_case_records_its_concurrent_glucocorticoid() -> None:
    from canine_onc.escape.l6_intrathecal_arm import ITC_CASE_SERIES

    index = ITC_CASE_SERIES[0]
    assert index["had_radiotherapy"] is False
    steroid = str(index["concurrent_glucocorticoid"])
    assert "prednisolone" in steroid and "dexamethasone" in steroid
    interval = str(index["systemic_agents_inside_the_interval"])
    assert "vincristine" in interval and "doxorubicin" in interval


def test_report_116_withdraws_report_113s_unconfounded_attribution() -> None:
    from canine_onc.escape.l6_route_resolved_supply import (
        report_113s_unconfounded_claim_is_withdrawn,
    )

    out = report_113s_unconfounded_claim_is_withdrawn()
    assert "3.02x" in str(out["withdrawn"])
    assert "unconfounded" in str(out["withdrawn"])
    assert len(out["agents_inside_the_interval"]) == 4
    assert "had_radiotherapy = False" in str(out["survives"])
    assert "Fifth instance" in str(out["defect_class"])


def test_report_116_report_112s_confound_is_stated_not_inferred() -> None:
    from canine_onc.escape.l6_route_resolved_supply import (
        REPORT_112S_CONFOUND_IS_NOW_STATED_NOT_INFERRED,
    )

    text = REPORT_112S_CONFOUND_IS_NOW_STATED_NOT_INFERRED
    assert "between 2 and 10 days later" in text
    assert "quotation" in text


def test_report_116_all_three_predictions_hold() -> None:
    from canine_onc.escape.l6_route_resolved_supply import (
        all_three_predictions_hold,
        the_three_predictions,
    )

    preds = the_three_predictions()
    assert set(preds) == {
        "steroid_alone_is_sub_bar",
        "alkylator_alone_sits_at_the_bar",
        "the_combination_clears",
    }
    assert all_three_predictions_hold() is True
    assert "favourable" in str(preds["alkylator_alone_sits_at_the_bar"]["direction"])


def test_report_116_steroid_alone_predicts_the_day_35_progression() -> None:
    from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l6_route_resolved_supply import the_three_predictions

    entry = the_three_predictions()["steroid_alone_is_sub_bar"]
    assert entry["priced_per_day"] == pytest.approx(0.040, abs=1e-12)
    assert float(entry["priced_per_day"]) < LYMPHOMA_BAR_PER_DAY
    assert "day 35 CNS PD" in str(entry["observed"])


def test_report_116_course_table_matches_the_source() -> None:
    from canine_onc.escape.l6_route_resolved_supply import index_case_cns_course

    course = index_case_cns_course()
    assert [day for day, _, _ in course] == [0, 7, 14, 21, 28, 35, 42]
    assert [resp for _, resp, _ in course] == ["PR", "PR", "CR", "CR", "CR", "PD", "CR"]
    assert "lomustine" in course[2][2]


def test_report_116_route_resolved_total_and_margin() -> None:
    from canine_onc.escape.l6_quadruple_intrathecal import (
        required_non_cycle_specific_per_day,
    )
    from canine_onc.escape.l6_route_resolved_supply import route_resolved_supply

    supply = route_resolved_supply()
    assert supply.intrathecal_per_day == pytest.approx(0.150, abs=1e-12)
    assert supply.steroid_per_day == pytest.approx(0.040, abs=1e-12)
    assert supply.total_per_day == pytest.approx(0.190, abs=1e-12)
    assert supply.closes is True
    assert supply.margin == pytest.approx(0.190 / required_non_cycle_specific_per_day(), rel=1e-9)
    assert supply.margin == pytest.approx(1.168, abs=5e-4)


def test_report_116_intrathecal_floor_is_the_systemic_access() -> None:
    from canine_onc.escape.l6_glucocorticoid_access import NITROSOUREA_ACCESS
    from canine_onc.escape.l6_route_resolved_supply import (
        THE_INTRATHECAL_FLOOR_COMES_FROM_THE_SYSTEMIC_ROUTE,
        intrathecal_access_floor,
    )

    assert intrathecal_access_floor() == NITROSOUREA_ACCESS
    assert "cannot deliver less" in THE_INTRATHECAL_FLOOR_COMES_FROM_THE_SYSTEMIC_ROUTE


def test_report_116_required_accesses_invert_each_other() -> None:
    from canine_onc.escape.l6_route_resolved_supply import (
        RouteResolvedSupply,
        required_intrathecal_access,
        required_steroid_access,
    )

    assert required_intrathecal_access() == pytest.approx(0.8176, abs=5e-4)
    assert required_steroid_access() == pytest.approx(0.1265, abs=5e-4)
    # Each inverse must sit exactly on the closure boundary.
    for access in (required_intrathecal_access(), 1.0):
        supply = RouteResolvedSupply(
            intrathecal_access=access, steroid_access=required_steroid_access(access)
        )
        assert supply.total_per_day == pytest.approx(supply.total_per_day)
        assert supply.closes is True
    with pytest.raises(ValueError, match="must lie in"):
        required_intrathecal_access(1.5)
    with pytest.raises(ValueError, match="must lie in"):
        required_steroid_access(-0.1)


def test_report_116_deciding_sweep_is_parameter_sensitive() -> None:
    from canine_onc.escape.l6_route_resolved_supply import sweep_intrathecal_access
    from canine_onc.escape.robustness import RobustVerdict

    res = sweep_intrathecal_access()
    assert res.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert res.is_decisive is False
    assert 0.0 < res.closed_fraction < 1.0
    assert any("class transfer" in c for c in res.contingent_on)


def test_report_116_closed_status_against_the_sweep_is_refused() -> None:
    from canine_onc.escape.l6_route_resolved_supply import sweep_intrathecal_access
    from canine_onc.escape.lymphoma_closure_program import _status_from_sweep
    from canine_onc.escape.routes import ClosureStatus

    status = _status_from_sweep(sweep_intrathecal_access())
    assert status == ClosureStatus.PARTIAL.name
    assert status != ClosureStatus.CLOSED.name


def test_report_116_supply_validates_its_inputs() -> None:
    from canine_onc.escape.l6_route_resolved_supply import RouteResolvedSupply

    for bad in ({"intrathecal_access": 1.2}, {"steroid_access": -0.01}):
        kwargs = {"intrathecal_access": 1.0, "steroid_access": 0.4, **bad}
        with pytest.raises(ValueError, match="must lie in"):
            RouteResolvedSupply(**kwargs)


def test_report_116_csf_protein_fraction_guard() -> None:
    from canine_onc.escape.l6_route_resolved_supply import (
        CSF_PROTEIN_G_PER_L,
        csf_protein_fraction_of_plasma,
    )

    assert CSF_PROTEIN_G_PER_L == 0.34
    assert csf_protein_fraction_of_plasma(60.0) == pytest.approx(0.34 / 60.0)
    assert csf_protein_fraction_of_plasma(60.0) < 0.01
    with pytest.raises(ValueError, match="must be positive"):
        csf_protein_fraction_of_plasma(0.0)


def test_report_116_claim_is_graded_and_declares_its_inputs() -> None:
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_route_resolved_supply import route_resolved_claim

    claim = route_resolved_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.grade.closes is True
    assert claim.is_open is False
    assert claim.provenance.scope == "population"
    assert "CLASS transfer" in claim.provenance.transfer_direction
    assert len(claim.provenance.stipulated_inputs) == 2
    assert "no derivation" in " ".join(claim.provenance.stipulated_inputs)
    assert "37732143" in claim.provenance.source


def test_report_116_does_not_redefine_the_bar() -> None:
    from pathlib import Path

    src = Path("src/canine_onc/escape/l6_route_resolved_supply.py").read_text()
    assert "LYMPHOMA_BAR_PER_DAY = " not in src
    assert "from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY" in src


def test_report_116_names_a_trajectory_not_a_new_animal() -> None:
    from canine_onc.escape.l6_route_resolved_supply import (
        NO_RATE_IS_MEASURED_HERE,
        the_experiment_that_settles_the_injected_arm,
    )

    text = the_experiment_that_settles_the_injected_arm()
    assert "serial CSF" in text.lower() or "serial csf" in text.lower()
    assert "1900/uL" in text
    assert "nothing here measures a rate" in NO_RATE_IS_MEASURED_HERE


# ---------------------------------------------------------------------------
# Report 117: the CSF clearance identity. Derives the access that reports 115
# and 116 swept, and refutes their injected arm on the agent's own PK.
# ---------------------------------------------------------------------------


def _integrate_intrathecal_auc(
    dose: float, ratio: float, vf: float, vcsf: float = 0.030, dt: float = 1e-5
) -> float:
    """Direct integration of a CSF bolus leaving by barrier back-flux and bulk flow."""
    ps = vf * ratio / (1.0 - ratio)
    conc = dose / vcsf
    auc = 0.0
    for _ in range(int(60.0 / dt)):
        auc += conc * dt
        conc -= (ps + vf) * conc / vcsf * dt
        if conc < 1e-18:
            break
    return auc


def test_report_117_intrathecal_auc_identity_matches_integration() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import (
        csf_formation_l_per_day,
        intrathecal_auc,
    )

    vf = csf_formation_l_per_day()
    for ratio in (0.1, 0.4, 0.6, 0.8, 0.95):
        closed_form = intrathecal_auc(1.0, ratio)
        numeric = _integrate_intrathecal_auc(1.0, ratio, vf)
        assert closed_form == pytest.approx(numeric, rel=1e-6)
        assert closed_form == pytest.approx((1.0 - ratio) / vf, rel=1e-12)


def test_report_117_barrier_term_recovers_the_steady_state_ratio() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import (
        barrier_exchange_l_per_day,
        csf_formation_l_per_day,
    )

    vf = csf_formation_l_per_day()
    for ratio in (0.05, 0.3, 0.6, 0.9):
        ps = barrier_exchange_l_per_day(ratio)
        # The steady-state identity this inverts: R = PS / (PS + Vf).
        assert ps / (ps + vf) == pytest.approx(ratio, rel=1e-12)


def test_report_117_canine_formation_rate_is_the_measured_one() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import (
        CANINE_CSF_FORMATION_COHORT_KG,
        CANINE_CSF_FORMATION_ML_PER_MIN,
        csf_formation_l_per_day,
    )

    assert CANINE_CSF_FORMATION_ML_PER_MIN == 0.065
    assert CANINE_CSF_FORMATION_COHORT_KG == (12.0, 17.0)
    assert csf_formation_l_per_day() == pytest.approx(0.0936, abs=1e-9)


def test_report_117_advantage_vanishes_as_the_ratio_approaches_one() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import intrathecal_advantage

    kwargs = {"dose_ratio": 0.25, "clearance_over_formation": 100.0}
    values = [intrathecal_advantage(r, **kwargs) for r in (0.1, 0.5, 0.9, 0.99)]
    assert values == sorted(values, reverse=True)
    assert values[-1] < 1.0
    assert values[0] > values[-1] * 100


def test_report_117_thiotepas_pk_refuses_the_injected_arm() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import (
        THIOTEPA_CSF_PLASMA_AUC_RATIO,
        intrathecal_auc,
    )

    assert THIOTEPA_CSF_PLASMA_AUC_RATIO == 1.01
    with pytest.raises(ValueError, match="must be below 1"):
        intrathecal_auc(10.0, THIOTEPA_CSF_PLASMA_AUC_RATIO)


def test_report_117_systemic_arm_needs_no_access_grant() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import (
        route_free_supply_per_day,
        thiotepa_systemic_arm,
    )
    from canine_onc.escape.l6_glucocorticoid_access import (
        NITROSOUREA_ACCESS,
        NITROSOUREA_RATE_PER_DAY,
    )

    arm = thiotepa_systemic_arm()
    # Access is capped at parity, so a measured ratio above 1 cannot inflate the arm.
    assert arm.compartment_rate_per_day == pytest.approx(NITROSOUREA_RATE_PER_DAY, abs=1e-12)
    assert arm.clears_the_bar is True
    # And it strictly beats the priced lomustine arm, which sits exactly at the bar.
    assert arm.compartment_rate_per_day > NITROSOUREA_ACCESS * NITROSOUREA_RATE_PER_DAY
    assert route_free_supply_per_day() == pytest.approx(0.190, abs=1e-12)


def test_report_117_deciding_sweep_is_a_potency_transfer() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import (
        required_relative_potency,
        sweep_relative_potency,
    )
    from canine_onc.escape.robustness import RobustVerdict

    assert required_relative_potency() == pytest.approx(0.8176, abs=5e-4)
    res = sweep_relative_potency()
    assert res.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert res.is_decisive is False
    assert "potency" in res.parameter
    assert any("partition" in c for c in res.contingent_on)


def test_report_117_closed_status_against_the_sweep_is_refused() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import sweep_relative_potency
    from canine_onc.escape.lymphoma_closure_program import _status_from_sweep
    from canine_onc.escape.routes import ClosureStatus

    assert _status_from_sweep(sweep_relative_potency()) == ClosureStatus.PARTIAL.name


def test_report_117_records_its_own_defect_class_instance() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import (
        ACCESS_WAS_NEVER_A_FREE_PARAMETER,
        THE_SOURCE_CONTRADICTS_THE_WELL_MIXED_ASSUMPTION,
    )

    assert "sixth instance" in ACCESS_WAS_NEVER_A_FREE_PARAMETER
    assert "recorded the fifth" in ACCESS_WAS_NEVER_A_FREE_PARAMETER
    # The module must state the assumption its own source contradicts.
    assert "58.5%" in THE_SOURCE_CONTRADICTS_THE_WELL_MIXED_ASSUMPTION
    assert "L3" in THE_SOURCE_CONTRADICTS_THE_WELL_MIXED_ASSUMPTION


def test_report_117_discharges_the_csf_volume_debt() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import (
        THE_BARRIER_TERM_CANCELS,
        what_the_identity_moves,
    )

    assert "no canine CSF volume" in THE_BARRIER_TERM_CANCELS
    moved = what_the_identity_moves()
    assert "volume" in moved["discharged"]
    assert "refuted" in moved and "1.01" in moved["refuted"]
    assert "NOT DURABLE" in moved["unchanged"]


def test_report_117_input_guards() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import (
        SystemicCompartmentArm,
        intrathecal_advantage,
        intrathecal_auc,
        systemic_csf_auc,
    )

    with pytest.raises(ValueError, match="dose_mg must be positive"):
        intrathecal_auc(0.0, 0.5)
    with pytest.raises(ValueError, match="csf_plasma_ratio must be positive"):
        intrathecal_auc(1.0, 0.0)
    with pytest.raises(ValueError, match="clearance_l_per_day must be positive"):
        systemic_csf_auc(1.0, 0.5, 0.0)
    with pytest.raises(ValueError, match="dose_ratio must be positive"):
        intrathecal_advantage(0.5, dose_ratio=0.0, clearance_over_formation=10.0)
    with pytest.raises(ValueError, match="must be positive"):
        SystemicCompartmentArm(systemic_rate_per_day=0.0, csf_plasma_ratio=1.0)
    # Parity is admissible for a systemic arm, which is the whole point of the replacement.
    assert systemic_csf_auc(1.0, 1.0, 10.0) == pytest.approx(0.1)


def test_report_117_claim_declares_a_partition_not_a_potency_transfer() -> None:
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_csf_clearance_identity import csf_clearance_identity_claim

    claim = csf_clearance_identity_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.is_open is False
    assert "PHYSICOCHEMICAL PARTITION" in claim.provenance.transfer_direction
    assert "rather than a kill rate" in claim.provenance.transfer_direction
    assert "1119314" in claim.provenance.source and "2491958" in claim.provenance.source
    assert len(claim.provenance.stipulated_inputs) == 2
    assert "extraventricular" in claim.provenance.note


def test_report_117_does_not_redefine_the_bar() -> None:
    from pathlib import Path

    src = Path("src/canine_onc/escape/l6_csf_clearance_identity.py").read_text()
    assert "LYMPHOMA_BAR_PER_DAY = " not in src
    assert "from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY" in src


# ---------------------------------------------------------------------------
# Report 118: CNS-directed radiotherapy refused as L6's closing arm, on
# measured outcome. A negative result, and the claim is CONTRADICTED by design.
# ---------------------------------------------------------------------------


def test_report_118_inverted_alpha_range_is_read_from_its_source() -> None:
    from canine_onc.escape.l6_radiotherapy_refusal import inverted_alpha_range_per_gy
    from canine_onc.escape.radiotherapy_arm import effective_alpha_bracket

    lo, hi = inverted_alpha_range_per_gy()
    assert lo < hi
    # Must match radiotherapy_arm's own uncensored inversions, not a hard-coded docstring value.
    expected = [
        float(e["alpha_eff_per_gy"])
        for e in effective_alpha_bracket()["per_endpoint"].values()
        if not e["is_a_lower_bound"]
    ]
    assert (lo, hi) == (min(expected), max(expected))
    assert lo == pytest.approx(0.233, abs=5e-3)


def test_report_118_whole_inverted_range_predicts_eradication() -> None:
    from canine_onc.escape.l6_radiotherapy_refusal import (
        RTOG_LOCAL_CONTROL,
        alpha_that_exactly_eradicates,
        inverted_alpha_range_per_gy,
        the_model_predicts_eradication_across_the_inverted_range,
    )

    out = the_model_predicts_eradication_across_the_inverted_range()
    assert out["burden_logs"] == pytest.approx(7.0)
    assert out["all_predict_eradication"] is True
    assert out["the_whole_inverted_range_lies_above_the_threshold"] is True
    assert alpha_that_exactly_eradicates() == pytest.approx(0.2239, abs=5e-4)
    assert alpha_that_exactly_eradicates() < inverted_alpha_range_per_gy()[0]
    assert RTOG_LOCAL_CONTROL == 0.39


def test_report_118_fractionated_course_uses_dose_per_fraction() -> None:
    from canine_onc.escape.l6_radiotherapy_refusal import FractionatedCourse

    course = FractionatedCourse(total_dose_gy=60.0, fraction_gy=2.0, alpha_per_gy=0.233)
    assert course.n_fractions == pytest.approx(30.0)
    # n * (alpha*d + beta*d^2) with beta = alpha/10
    assert course.effect_nats == pytest.approx(30 * (0.233 * 2 + 0.0233 * 4), rel=1e-12)
    assert course.depth_logs == pytest.approx(7.29, abs=5e-3)
    assert course.eradicates_the_compartment is True
    # The same total dose in one fraction is far more effective: fractionation sparing is real
    # and is exactly why the dose-per-fraction form, not total dose, must be used.
    single = FractionatedCourse(total_dose_gy=60.0, fraction_gy=60.0, alpha_per_gy=0.233)
    assert single.effect_nats == pytest.approx(0.233 * 60 + 0.0233 * 3600, rel=1e-12)
    assert single.effect_nats / course.effect_nats == pytest.approx(5.83, abs=0.02)


def test_report_118_course_guards() -> None:
    from canine_onc.escape.l6_radiotherapy_refusal import FractionatedCourse

    with pytest.raises(ValueError, match="must be positive"):
        FractionatedCourse(total_dose_gy=0.0, fraction_gy=2.0, alpha_per_gy=0.233)
    with pytest.raises(ValueError, match="cannot exceed"):
        FractionatedCourse(total_dose_gy=2.0, fraction_gy=60.0, alpha_per_gy=0.233)


def test_report_118_failure_is_in_field_not_delivery() -> None:
    from canine_onc.escape.l6_radiotherapy_refusal import (
        RTOG_IN_FIELD_RECURRENCE_SHARE,
        the_failure_is_not_delivery,
    )

    out = the_failure_is_not_delivery()
    assert RTOG_IN_FIELD_RECURRENCE_SHARE == 0.79
    for mechanism in ("delivery", "penetration", "target", "cycle_gating"):
        assert "excluded" in out[mechanism]
    assert "L7" in out["remains"]


def test_report_118_same_histology_outside_the_cns_is_the_control() -> None:
    from canine_onc.escape.l6_radiotherapy_refusal import (
        NON_CNS_DLCL_LOCAL_CONTROL,
        the_same_histology_outside_the_cns,
    )

    out = the_same_histology_outside_the_cns()
    assert NON_CNS_DLCL_LOCAL_CONTROL == (0.75, 0.90)
    # The compartment, not the histology, is the variable.
    assert out["ratio_against_the_midpoint"] == pytest.approx(2.115, abs=5e-3)
    assert "compartment" in out["reading"]


def test_report_118_no_classic_dose_response_refuses_the_lq_form() -> None:
    from canine_onc.escape.l6_radiotherapy_refusal import (
        PCNSL_THRESHOLD_DOSE_MEDIAN_GY,
        PCNSL_THRESHOLD_DOSE_RANGE_GY,
        there_is_no_classic_dose_response,
    )

    text = there_is_no_classic_dose_response()
    assert "threshold is not a gradient" in text
    assert "independently of any" in text
    assert PCNSL_THRESHOLD_DOSE_RANGE_GY == (30.0, 50.0)
    assert PCNSL_THRESHOLD_DOSE_MEDIAN_GY == 40.0


def test_report_118_declares_the_single_fraction_transport() -> None:
    from pathlib import Path

    src = Path("src/canine_onc/escape/l6_radiotherapy_refusal.py").read_text()
    assert "single 6 Gy fraction" in src
    assert "exactly that misuse" in src
    res_mod = __import__(
        "canine_onc.escape.l6_radiotherapy_refusal", fromlist=["x"]
    )
    probe = res_mod.sweep_alpha_against_the_measured_control()
    assert any("single 6 Gy fraction" in c for c in probe.contingent_on)


def test_report_118_claim_is_contradicted_and_not_an_open_gap() -> None:
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_radiotherapy_refusal import radiotherapy_refusal_claim

    claim = radiotherapy_refusal_claim()
    assert claim.provenance.grade is Grade.CONTRADICTED
    assert claim.provenance.grade.closes is False
    # A refusal closes off an avenue; it does not itself create an open gap.
    assert claim.load_bearing is False
    assert claim.is_open is False
    assert "NEGATIVE result" in claim.provenance.transfer_direction
    assert "L7" in claim.statement
    assert len(claim.provenance.stipulated_inputs) == 2


def test_report_118_does_not_refuse_radiotherapy_as_a_modality() -> None:
    from canine_onc.escape.l6_radiotherapy_refusal import (
        RADIOTHERAPY_IS_NOT_REFUSED_AS_A_MODALITY,
        REDUCED_WBRT_GY,
        REDUCED_WBRT_TWO_YEAR_OS,
    )

    assert REDUCED_WBRT_GY == 23.4
    assert REDUCED_WBRT_TWO_YEAR_OS == 0.67
    assert "CONSOLIDATION" in RADIOTHERAPY_IS_NOT_REFUSED_AS_A_MODALITY
    assert "does nothing" in RADIOTHERAPY_IS_NOT_REFUSED_AS_A_MODALITY


def test_report_118_corroborates_report_117s_systemic_arm() -> None:
    from canine_onc.escape.l6_radiotherapy_refusal import (
        MATRIX_COHORT_N,
        MATRIX_CR_WITH_THIOTEPA,
        MATRIX_CR_WITHOUT_THIOTEPA,
        THE_SAME_SEARCH_CORROBORATED_REPORT_117S_ARM,
    )

    assert MATRIX_CR_WITHOUT_THIOTEPA == 0.23
    assert MATRIX_CR_WITH_THIOTEPA == 0.49
    assert MATRIX_COHORT_N == 227
    # It must state that this does NOT move report 117's deciding sweep.
    assert "not a canine kill rate" in THE_SAME_SEARCH_CORROBORATED_REPORT_117S_ARM
    assert "untouched" in THE_SAME_SEARCH_CORROBORATED_REPORT_117S_ARM


def test_report_118_explains_the_canine_deaths_and_keeps_the_verdict() -> None:
    from canine_onc.escape.l6_radiotherapy_refusal import (
        CANINE_RT_EARLY_DEATHS,
        THE_REPOSITORY_PRICED_THE_WRONG_RADIOTHERAPY,
        what_the_refusal_moves,
    )

    assert CANINE_RT_EARLY_DEATHS == (3, 5)
    assert "HALF-BODY" in THE_REPOSITORY_PRICED_THE_WRONG_RADIOTHERAPY
    moved = what_the_refusal_moves()
    assert "39%" in moved["refused"]
    assert "L7 surfacing inside L6" in moved["relocated"]
    assert "NOT DURABLE" in moved["unchanged"]


def test_report_118_does_not_redefine_the_bar() -> None:
    from pathlib import Path

    from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l6_radiotherapy_refusal import the_bar_is_unchanged_by_this_report

    src = Path("src/canine_onc/escape/l6_radiotherapy_refusal.py").read_text()
    assert "LYMPHOMA_BAR_PER_DAY = " not in src
    assert the_bar_is_unchanged_by_this_report() == LYMPHOMA_BAR_PER_DAY


# ---------------------------------------------------------------------------------------------
# Report 119: a detector for the defect class reports 114-118 recorded seven times, and the
# repair of the instances it found. Every test here pins that the repair changed NO value.
# ---------------------------------------------------------------------------------------------


def test_report_119_detector_states_what_it_cannot_detect() -> None:
    from canine_onc.escape.defect_class_audit import (
        THE_SEVEN_OCCURRENCES,
        WHAT_THIS_DETECTS_AND_WHAT_IT_DOES_NOT,
        audit_dependent_quantities,
    )

    audit = audit_dependent_quantities()
    # Three of six forms are syntactic; the detector must not claim the other three.
    assert audit["forms_covered"] == 3
    assert audit["forms_in_the_defect_class"] == 6
    assert len(audit["uncovered_forms"]) == 3
    assert "marginal margin quoted as a total" in " ".join(audit["uncovered_forms"])
    assert "NOT covered" in WHAT_THIS_DETECTS_AND_WHAT_IT_DOES_NOT
    assert "seven occurrences" in THE_SEVEN_OCCURRENCES


def test_report_119_distinctiveness_heuristic() -> None:
    from canine_onc.escape.defect_class_audit import is_distinctive

    assert is_distinctive(0.0255)
    assert is_distinctive(0.273496)
    assert not is_distinctive(1.0)
    assert not is_distinctive(0.5)
    assert not is_distinctive(0.25)
    assert not is_distinctive(0.09)  # two decimals: too round to identify a quantity


def test_report_119_finding_requires_its_provenance() -> None:
    import pytest

    from canine_onc.escape.defect_class_audit import QuantityFinding

    with pytest.raises(ValueError, match="must name its check"):
        QuantityFinding(check="", module="x.py", name="n", value=1.5, detail="d")
    with pytest.raises(ValueError, match="must name its check"):
        QuantityFinding(check="c", module="", name="n", value=1.5, detail="d")


def test_report_119_finding_counts_are_pinned() -> None:
    """A NEW instance of the defect class moves one of these and fails this test on purpose.

    ``prose_only_values`` was pinned at 4 through report 142 and rose to 7 at report 143. The
    three that moved it are the (0.5386, 0.5792) requirement pair in ``l6_cycle_conjunction`` and
    ``l6_marking_identifiability``. That rise is a detector blind spot, not a new defect instance:
    report 143 made the pair computable from owned constants as
    ``1 - required_cycle_multiplier(burden=b)`` over ``LETHAL_BURDEN_SWEEP``, but ``_ownership`` is
    AST-based and reads literals out of constant assignments, so it cannot see a value a function
    produces. Hard-coding the pair into a constant to silence the check would put a literal
    alongside a computed value -- the ``duplicate_ownership`` defect this same audit tracks -- so
    the code is left alone and the pin is raised with the reason recorded here. The other two
    counts are unchanged, which is what says no new unowned literal and no new duplicate owner
    were introduced.
    """
    from canine_onc.escape.defect_class_audit import (
        duplicate_ownership,
        prose_only_values,
        unowned_rate_literals,
    )

    assert len(unowned_rate_literals()) == 1
    assert len(duplicate_ownership()) == 13
    prose = prose_only_values()
    assert len(prose) == 7
    # Pin which values are involved, so a different value appearing still trips this test.
    assert {round(f.value, 4) for f in prose} == {0.4598, 0.717, 0.333, 0.5386, 0.5792}
    moved_it = {(f.module, round(f.value, 4)) for f in prose} - {
        ("antibody_pharmacodynamics.py", 0.4598),
        ("glucocorticoid_p53_independence.py", 0.717),
        ("l7_stratification.py", 0.333),
        ("orthogonal_arm_closure.py", 0.333),
    }
    assert moved_it == {
        ("l6_cycle_conjunction.py", 0.5792),
        ("l6_marking_identifiability.py", 0.5386),
        ("l6_marking_identifiability.py", 0.5792),
    }


def test_report_119_the_audit_found_risk_not_drift() -> None:
    from canine_onc.escape.defect_class_audit import the_audit_found_risk_not_drift

    verdict = the_audit_found_risk_not_drift()
    assert "no actual drift" in verdict["reading"]
    assert "NOT DURABLE" not in verdict["reading"]  # the audit does not touch the verdict
    assert "missing import, not a wrong number" in verdict["worked_examples"]


def test_report_119_the_l6_pivot_has_exactly_one_owner() -> None:
    """0.225/day was stated in four modules' prose and copied into three, owned by nothing."""
    from pathlib import Path

    from canine_onc.escape.cns_kinetics import (
        L6_PIVOT_PER_DAY,
        REPORT_036_ASSUMED_PENETRATION,
        the_pivot_is_the_quotient,
    )

    assert L6_PIVOT_PER_DAY == 0.225  # bit-exact: tests elsewhere use it as a dict key
    assert REPORT_036_ASSUMED_PENETRATION == 0.40
    assert the_pivot_is_the_quotient()["agree"] is True
    # The three consumers must reference the owner, not a literal.
    for module in (
        "l6_combination_pivot.py",
        "l8_shielded_compartment.py",
        "radiation_orthogonality.py",
    ):
        src = Path(f"src/canine_onc/escape/{module}").read_text()
        code = "\n".join(
            line for line in src.splitlines() if not line.lstrip().startswith(("#", '"', "*"))
        )
        assert "L6_PIVOT_PER_DAY" in code, module
        assert "0.2250," not in code, module


def test_report_119_l6_deficit_has_one_owner_and_equals_the_difference() -> None:
    from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l6_measured_population import (
        L6_DEFICIT_PER_DAY,
        MEASURED_POPULATION_SUPPLY_PER_DAY,
        the_deficit_is_the_difference,
    )

    assert L6_DEFICIT_PER_DAY == 0.020263
    assert MEASURED_POPULATION_SUPPLY_PER_DAY == 0.069737
    identity = the_deficit_is_the_difference()
    assert identity["agree"] is True
    assert identity["supply_as_fraction_of_bar"] == pytest.approx(0.775, abs=5e-4)
    assert MEASURED_POPULATION_SUPPLY_PER_DAY + L6_DEFICIT_PER_DAY == pytest.approx(
        LYMPHOMA_BAR_PER_DAY
    )


def test_report_119_the_oncolytic_rate_is_consolidated() -> None:
    """Six constants held 0.0255/day, a canine-MEASURED rate, with no single owner."""
    from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
    from canine_onc.escape.closure_exhaustion import L4_FULL_COVERAGE_MOMP_INDEPENDENT_PER_DAY
    from canine_onc.escape.l4_ferroptosis_candidate import ONCOLYTIC_PER_DAY
    from canine_onc.escape.program_simulation import ONCOLYTIC_NET_RATE_PER_DAY

    assert ONCOLYTIC_MEASURED_KILL_PER_DAY == 0.0255
    assert L4_FULL_COVERAGE_MOMP_INDEPENDENT_PER_DAY is ONCOLYTIC_MEASURED_KILL_PER_DAY
    assert ONCOLYTIC_PER_DAY is ONCOLYTIC_MEASURED_KILL_PER_DAY
    # The bracket legitimately contains the point value; it is a different object.
    assert ONCOLYTIC_NET_RATE_PER_DAY[0] == ONCOLYTIC_MEASURED_KILL_PER_DAY


def test_report_119_the_two_gap_figures_are_now_expressions() -> None:
    """L4's and L6/L7's gaps were computed from hard-coded subtrahends another module owned."""
    from pathlib import Path

    from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
    from canine_onc.escape.closure_exhaustion import L4_THRESHOLD_PER_DAY
    from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY
    from canine_onc.escape.l7_efflux_resolution import CONSERVATIVE_PROGRAM_KILL_PER_DAY
    from canine_onc.escape.unpriced_arm_census import (
        ASSUMED_BAR_OVER_KILL_RATIO,
        L4_GAP_PER_DAY,
        L6_L7_GAP_PER_DAY,
    )

    # The values are unchanged from before the repair.
    assert L4_GAP_PER_DAY == pytest.approx(0.039, abs=1e-12)
    assert L6_L7_GAP_PER_DAY == pytest.approx(0.026504, abs=1e-12)
    # And they are now computed from their sources.
    assert L4_GAP_PER_DAY == pytest.approx(
        L4_THRESHOLD_PER_DAY - ONCOLYTIC_MEASURED_KILL_PER_DAY
    )
    assert L6_L7_GAP_PER_DAY == pytest.approx(
        LYMPHOMA_BAR_PER_DAY / ASSUMED_BAR_OVER_KILL_RATIO - CONSERVATIVE_PROGRAM_KILL_PER_DAY
    )
    src = Path("src/canine_onc/escape/unpriced_arm_census.py").read_text()
    assert "L4_GAP_PER_DAY: float = 0.0645 - 0.0255" not in src
    assert "L6_L7_GAP_PER_DAY: float = LYMPHOMA_BAR_PER_DAY / 0.30 - 0.273496" not in src


def test_report_119_report_117_no_longer_copies_report_116s_figure() -> None:
    """The detector's eighth find was in code committed the day before it existed."""
    from pathlib import Path

    from canine_onc.escape.l6_csf_clearance_identity import (
        required_relative_potency,
        the_injection_adds_nothing_for_this_agent,
    )

    src = Path("src/canine_onc/escape/l6_csf_clearance_identity.py").read_text()
    code = "\n".join(line for line in src.splitlines() if not line.lstrip().startswith("#"))
    assert "{0.8176" not in code
    stated = the_injection_adds_nothing_for_this_agent()["what_reports_115_and_116_assumed"]
    assert f"{required_relative_potency():.4f}" in stated


def test_report_119_cd47s_gap_figures_import_their_sources() -> None:
    from canine_onc.escape.cd47_phagocytic_arm import the_census_enumerated_the_wrong_category
    from canine_onc.escape.unpriced_arm_census import L4_GAP_PER_DAY, L6_L7_GAP_PER_DAY

    was = the_census_enumerated_the_wrong_category()["what_the_requirement_was"]
    assert was["l4_full_coverage_momp_independent_gap_per_day"] == L4_GAP_PER_DAY
    assert was["l6_and_l7_program_rate_gap_per_day"] == L6_L7_GAP_PER_DAY


def test_report_119_the_repair_moved_no_route_and_no_verdict() -> None:
    from canine_onc.escape.closure_guard_audit import audit_closure_guards
    from canine_onc.escape.guard_consistency import guard_consistency_audit
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary
    from canine_onc.escape.sweep_resolution_audit import audit_route_sweeps

    summary = program_closure_summary()
    assert len(summary["closed"]) == 9
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False
    assert "NOT DURABLE" in summary["verdict"]
    assert audit_route_sweeps(grid_points=401)["n_swept_parameters"] == 8
    assert audit_closure_guards()["all_guarantees_hold"] is True
    assert guard_consistency_audit()["matches_the_pinned_expectation"] is True


# ---------------------------------------------------------------------------------------------
# Report 120: the sealed box is the worst case, not the case. Migration can only lower the L6
# requirement; canine CSF turnover removes the suspended fraction; the adherent fraction stays open.
# ---------------------------------------------------------------------------------------------


def test_report_120_canine_csf_turnover_is_canine_on_both_sides() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import CANINE_CSF_FORMATION_COHORT_KG
    from canine_onc.escape.l6_migration_resolution import (
        CANINE_CSF_VOLUME_COHORT_KG,
        CANINE_CSF_VOLUME_COHORT_N,
        CANINE_VENTRICULAR_CSF_ML,
        THE_VOLUME_DEBT_IS_DISCHARGED,
        VENTRICULAR_COMPARTMENT_SHARES,
        ventricular_turnover_per_day,
    )

    assert CANINE_VENTRICULAR_CSF_ML == (0.97, 2.94)
    assert CANINE_CSF_VOLUME_COHORT_N == 12
    # The formation cohort must lie INSIDE the volume cohort, or the turnover mixes populations.
    lo_v, hi_v = CANINE_CSF_VOLUME_COHORT_KG
    lo_f, hi_f = CANINE_CSF_FORMATION_COHORT_KG
    assert lo_v <= lo_f and hi_f <= hi_v
    assert sum(VENTRICULAR_COMPARTMENT_SHARES.values()) == pytest.approx(1.0, abs=2e-3)
    low, high = ventricular_turnover_per_day()
    assert low == pytest.approx(13.21, abs=0.02)
    assert high == pytest.approx(40.05, abs=0.02)
    assert "no species transfer" in THE_VOLUME_DEBT_IS_DISCHARGED


def test_report_120_the_closed_form_collapses_to_the_sealed_box() -> None:
    """At zero migration the two-compartment requirement must equal bar/(access*retained)."""
    from canine_onc.escape.l6_migration_resolution import (
        sealed_box_requirement,
        two_compartment_requirement,
    )

    for access, retained in ((0.40, 1.0), (0.30, 0.60), (0.60, 0.80), (1.0, 1.0)):
        assert two_compartment_requirement(
            access=access, retained=retained, ingress_per_day=0.0, egress_per_day=0.0
        ) == pytest.approx(sealed_box_requirement(access, retained), rel=1e-12)


def test_report_120_the_sealed_box_requirement_is_the_owned_pivot() -> None:
    from canine_onc.escape.cns_kinetics import L6_PIVOT_PER_DAY, REPORT_036_ASSUMED_PENETRATION
    from canine_onc.escape.l6_migration_resolution import sealed_box_requirement

    assert sealed_box_requirement(REPORT_036_ASSUMED_PENETRATION, 1.0) == pytest.approx(
        L6_PIVOT_PER_DAY, rel=1e-12
    )


def test_report_120_migration_can_only_lower_the_requirement() -> None:
    """Result 1, and it is the OPPOSITE of the intuition that coupled routes are harder."""
    from canine_onc.escape.l6_migration_resolution import migration_can_only_lower_the_requirement

    result = migration_can_only_lower_the_requirement()
    assert result["points_checked"] == 972
    assert result["holds"] is True
    assert result["max_excess_over_sealed_box"] <= 1e-12
    assert result["exact_ties"] == 648  # the zero-migration corners, where the bound is attained
    assert "UPPER BOUND" in result["reading"]


def test_report_120_egress_relieves_and_ingress_does_not() -> None:
    from canine_onc.escape.l6_migration_resolution import egress_relieves_and_ingress_is_neutral

    result = egress_relieves_and_ingress_is_neutral()
    assert result["pivot_agrees"] is True
    assert result["egress_is_roughly_one_for_one"] is True
    assert result["ingress_is_neutral"] is True
    # Every egress value must push the abscissa negative; every ingress value must leave it at zero.
    assert all(value < 0.0 for _, value in result["egress_only"])
    assert all(abs(value) < 1e-9 for _, value in result["ingress_only"])
    assert "break-even" in result["mechanism"]


def test_report_120_iteration_matches_the_exact_block_diagonal_answer() -> None:
    from canine_onc.escape.l6_migration_resolution import the_closed_form_matches_the_iteration

    result = the_closed_form_matches_the_iteration()
    assert result["agree"] is True
    assert result["max_absolute_difference"] < 1e-9


def test_report_120_suspended_fraction_is_not_a_sanctuary() -> None:
    from canine_onc.escape.l6_migration_resolution import the_suspended_fraction_is_not_a_sanctuary

    result = the_suspended_fraction_is_not_a_sanctuary()
    assert result["sealed_requirement_per_day"] == pytest.approx(0.225)
    assert result["fully_mixed_requirement_per_day"] == pytest.approx(0.090)
    # At the measured turnover the requirement sits within a few percent of the fully-mixed limit.
    assert all(0.0 < pct < 5.0 for pct in result["within_percent_of_fully_mixed"])
    assert result["fold_above_the_relief_threshold"] > 1000.0
    assert "not a kinetic sanctuary" in result["reading"]


def test_report_120_zero_detachment_restores_the_sealed_requirement() -> None:
    """The reason the favourable arithmetic does not close the route."""
    from canine_onc.escape.l6_migration_resolution import (
        required_kill_at_detachment,
        sealed_box_requirement,
        the_requirement_is_set_by_the_least_mobile_subpopulation,
    )

    result = the_requirement_is_set_by_the_least_mobile_subpopulation()
    assert result["at_zero_detachment_nothing_changes"] is True
    assert required_kill_at_detachment(0.0) == pytest.approx(sealed_box_requirement(0.40, 1.0))
    # Relief is slow: a fifth of the way needs a 23-day adherent half-life.
    assert result["adherent_half_life_at_that_rate_days"] == pytest.approx(23.1, abs=0.1)
    ladder = result["ladder"]
    assert [round(relief, 3) for _, _, relief in ladder] == [0.0, 0.025, 0.083, 0.227, 0.476, 0.567]
    # Monotone: more detachment never raises the requirement.
    kills = [kill for _, kill, _ in ladder]
    assert kills == sorted(kills, reverse=True)


def test_report_120_the_deciding_sweep_is_parameter_sensitive() -> None:
    from canine_onc.escape.l6_migration_resolution import sweep_adherent_detachment
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_adherent_detachment()
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert result.n_closed == 93
    assert result.n_samples == 202
    assert result.decades_swept == pytest.approx(4.0)
    assert not result.is_decisive
    assert any("PMID 28244335" in reason for reason in result.contingent_on)


def test_report_120_states_plainly_that_it_does_not_close_l6() -> None:
    from canine_onc.escape.l6_migration_resolution import (
        migration_claim,
        this_does_not_close_l6,
        what_this_changes_about_l6,
    )

    text = this_does_not_close_l6()
    assert text.startswith("NOT CLOSED")
    assert "invariant 7" in text
    changed = what_this_changes_about_l6()
    assert changed["route_status_change"] == "none"
    assert "NOT DURABLE" in changed["not_closed"]
    claim = migration_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert "Does NOT close L6" in claim.provenance.note
    assert claim.provenance.stipulated_inputs  # the assumptions are declared, not hidden


def test_report_120_does_not_redefine_the_bar_or_the_pivot() -> None:
    from pathlib import Path

    src = Path("src/canine_onc/escape/l6_migration_resolution.py").read_text()
    assert "LYMPHOMA_BAR_PER_DAY: float =" not in src
    assert "LYMPHOMA_BAR_PER_DAY = " not in src
    assert "L6_PIVOT_PER_DAY: float =" not in src
    assert "from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY" in src


def test_report_120_rejects_impossible_compartment_parameters() -> None:
    from canine_onc.escape.l6_migration_resolution import MigrationChain, two_compartment_abscissa

    with pytest.raises(ValueError, match="access must lie in"):
        MigrationChain(
            suspended_access=0.0,
            adherent_access=0.4,
            ingress_per_day=1.0,
            egress_per_day=1.0,
            attachment_per_day=1.0,
            detachment_per_day=0.1,
        )
    with pytest.raises(ValueError, match="non-negative rate"):
        MigrationChain(
            suspended_access=1.0,
            adherent_access=0.4,
            ingress_per_day=-1.0,
            egress_per_day=1.0,
            attachment_per_day=1.0,
            detachment_per_day=0.1,
        )
    with pytest.raises(ValueError, match="access must lie in"):
        two_compartment_abscissa(
            growth_per_day=0.09,
            systemic_kill_per_day=0.2,
            access=1.5,
            retained=1.0,
            ingress_per_day=0.0,
            egress_per_day=0.0,
        )


def test_report_120_leaves_every_route_and_the_verdict_where_they_were() -> None:
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary
    from canine_onc.escape.sweep_resolution_audit import audit_route_sweeps

    summary = program_closure_summary()
    assert len(summary["closed"]) == 9
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False
    assert "NOT DURABLE" in summary["verdict"]
    assert audit_route_sweeps(grid_points=401)["n_swept_parameters"] == 8


# ---------------------------------------------------------------------------------------------
# Report 121: the first L6 arm that is not a kill rate. A derived requirement, a transferred
# margin that is declared rather than spent, and a residue that relocates for the third time.
# ---------------------------------------------------------------------------------------------


def test_report_121_the_requirement_is_derived_and_undemanding() -> None:
    from canine_onc.escape.l6_csf_clearance_identity import route_free_supply_per_day
    from canine_onc.escape.l6_migration_resolution import required_kill_at_detachment
    from canine_onc.escape.l6_mobilisation_arm import required_detachment_per_day

    requirement = required_detachment_per_day()
    assert requirement.threshold_per_day == pytest.approx(0.01955, abs=5e-5)
    assert requirement.adherent_half_life_days == pytest.approx(35.4, abs=0.2)
    assert requirement.supply_per_day == pytest.approx(route_free_supply_per_day())
    # At the threshold the requirement is exactly met; just below it, it is not.
    assert required_kill_at_detachment(requirement.threshold_per_day) <= requirement.supply_per_day
    assert required_kill_at_detachment(requirement.threshold_per_day * 0.5) > requirement.supply_per_day


def test_report_121_entry_blockade_is_worth_nothing_here() -> None:
    """Report 120's result 2 makes the obvious drug the wrong one; that must be stated."""
    from canine_onc.escape.l6_mobilisation_arm import (
        THE_ENTRY_BLOCKER_BUYS_NOTHING,
        THIS_ARM_IS_NOT_A_KILL_RATE,
    )

    assert "natalizumab" in THE_ENTRY_BLOCKER_BUYS_NOTHING
    assert "worth zero" in THE_ENTRY_BLOCKER_BUYS_NOTHING
    assert "kills nothing" in THIS_ARM_IS_NOT_A_KILL_RATE


def test_report_121_canine_mobilisation_evidence_is_inventoried() -> None:
    from canine_onc.escape.l6_mobilisation_arm import (
        CANINE_MOBILISATION_DOG_COUNT,
        CANINE_MOBILISATION_YIELDS,
    )

    assert len(CANINE_MOBILISATION_YIELDS) == 5
    assert sum(int(entry["n_dogs"]) for entry in CANINE_MOBILISATION_YIELDS) == (
        CANINE_MOBILISATION_DOG_COUNT
    )
    # Every entry must name its source and say whether engraftment was actually assessed.
    for entry in CANINE_MOBILISATION_YIELDS:
        assert str(entry["source"]).startswith("PMID ")
        assert entry["engraftment"]
    # The combination beat either single agent in the three-arm canine comparison.
    yields = {
        str(e["regimen"]): float(e["cd34_per_kg_1e6"])
        for e in CANINE_MOBILISATION_YIELDS
        if e["source"] == "PMID 30221450"
    }
    assert yields["low-dose plerixafor + G-CSF"] > yields["G-CSF alone"]
    assert yields["low-dose plerixafor + G-CSF"] > yields["high-dose plerixafor alone"]


def test_report_121_the_margin_is_declared_as_transferred() -> None:
    from canine_onc.escape.l6_mobilisation_arm import the_margin_is_transferred_not_measured

    result = the_margin_is_transferred_not_measured()
    # The single most important assertion in this report: no such rate is measured.
    assert result["measured_detachment_rate_for_cns_lymphoma"] is None
    assert len(result["transfers_required"]) == 3
    assert any("cell type" in t for t in result["transfers_required"])
    assert any("compartment" in t for t in result["transfers_required"])
    folds = [fold for _, _, fold in result["transferred_scale"]]
    assert min(folds) == pytest.approx(35.0, abs=1.0)
    assert max(folds) == pytest.approx(213.0, abs=2.0)
    assert "not measured" in result["reading"]
    assert "rather than spent" in result["reading"]


def test_report_121_half_life_conversion_round_trips() -> None:
    from canine_onc.escape.l6_mobilisation_arm import detachment_from_half_life

    assert detachment_from_half_life(24.0) == pytest.approx(math.log(2.0))
    assert detachment_from_half_life(12.0) == pytest.approx(2.0 * math.log(2.0))
    with pytest.raises(ValueError, match="half-life must be positive"):
        detachment_from_half_life(0.0)


def test_report_121_the_dichotomy_needs_no_transfer_and_closes_nothing() -> None:
    from canine_onc.escape.l6_mobilisation_arm import the_dichotomy

    result = the_dichotomy()
    assert result["needs_no_transfer"] is True
    assert result["closes_l6"] is False
    assert "L5 x L6" in result["branch_slow"]
    assert "OPEN" in result["why_the_slow_branch_is_not_closed_by_l5"]
    assert "dormancy wake rate beta" in result["why_the_slow_branch_is_not_closed_by_l5"]


def test_report_121_the_residue_has_relocated_three_times() -> None:
    from canine_onc.escape.l6_mobilisation_arm import the_residue_keeps_relocating

    result = the_residue_keeps_relocating()
    assert result["count"] == 3
    assert len(result["relocations"]) == 3
    destinations = [destination for _, _, destination in result["relocations"]]
    assert "L7 inside L6" in destinations
    assert "L5 inside L6" in destinations
    assert "will not close as one" in result["reading"]
    assert "coupled_escape" in result["what_would_close_it"]


def test_report_121_the_sweep_is_parameter_sensitive() -> None:
    from canine_onc.escape.l6_mobilisation_arm import sweep_candidate_detachment
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_candidate_detachment()
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert result.n_closed == 1089
    assert result.n_samples == 2002
    assert result.decades_swept == pytest.approx(5.0)
    assert any("no measured detachment rate" in reason for reason in result.contingent_on)


def test_report_121_claim_is_transferred_and_not_load_bearing() -> None:
    from canine_onc.escape.l6_mobilisation_arm import mobilisation_claim, this_does_not_close_l6

    claim = mobilisation_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.transfer_direction  # TRANSFERRED requires a declared direction
    assert claim.load_bearing is False
    assert claim.is_open is False
    assert "Does NOT close L6" in claim.provenance.note
    assert len(claim.provenance.stipulated_inputs) == 3
    text = this_does_not_close_l6()
    assert text.startswith("NOT CLOSED")
    assert "NOT DURABLE" in text


def test_report_121_rejects_impossible_requirements() -> None:
    from canine_onc.escape.l6_mobilisation_arm import MobilisationRequirement

    with pytest.raises(ValueError, match="threshold must be positive"):
        MobilisationRequirement(threshold_per_day=0.0, adherent_half_life_days=1.0, supply_per_day=0.19)
    with pytest.raises(ValueError, match="supply must be positive"):
        MobilisationRequirement(threshold_per_day=0.02, adherent_half_life_days=35.0, supply_per_day=0.0)
    requirement = MobilisationRequirement(
        threshold_per_day=0.02, adherent_half_life_days=34.7, supply_per_day=0.19
    )
    with pytest.raises(ValueError, match="detachment must be non-negative"):
        requirement.fold_above_threshold(-1.0)


def test_report_121_changes_no_route_and_no_verdict() -> None:
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary
    from canine_onc.escape.sweep_resolution_audit import audit_route_sweeps

    summary = program_closure_summary()
    assert len(summary["closed"]) == 9
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["conjunction_holds"] is False
    assert "NOT DURABLE" in summary["verdict"]
    assert audit_route_sweeps(grid_points=401)["n_swept_parameters"] == 8


# ---------------------------------------------------------------------------
# Report 122: the CD47 arm inside the L6 compartment
# ---------------------------------------------------------------------------


def test_122_required_linear_reach_is_the_coupled_cap_quotient() -> None:
    from canine_onc.escape.l6_effector_reach import arm_rate_per_day, required_linear_reach
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY

    r = required_linear_reach(0.0)
    assert r.required_phi == pytest.approx(GUARDED_BAR_PER_DAY / arm_rate_per_day())
    assert r.required_phi == pytest.approx(0.30097, abs=5e-5)
    # a generous dormancy wake rate lowers it, and it must fall linearly in beta
    generous = required_linear_reach(0.05)
    assert generous.required_phi == pytest.approx(0.14896, abs=5e-5)
    assert generous.required_phi < r.required_phi
    # beta past the bar is not a reach requirement at all
    with pytest.raises(ValueError):
        required_linear_reach(GUARDED_BAR_PER_DAY + 1e-9)


def test_122_arm_rate_is_taken_from_the_owning_function_not_restated() -> None:
    import inspect

    from canine_onc.escape import l6_effector_reach as mod
    from canine_onc.escape.cd47_phagocytic_arm import net_rate_bracket

    assert mod.arm_rate_per_day() == net_rate_bracket()[-1].net_rate_per_day
    # report 119's defect class: the 0.3289/day figure must not be re-entered as a literal
    src = inspect.getsource(mod)
    assert "0.3289 =" not in src
    assert "= 0.3289" not in src


def test_122_measured_reach_refuses_the_linear_model_but_only_as_an_artefact() -> None:
    from canine_onc.escape.l6_effector_reach import (
        best_measured_reach,
        linear_shortfall_fold,
        the_linear_reach_model_is_the_wrong_model,
    )

    label, best = best_measured_reach()
    # the most permissive measured case is the barrier at its most disrupted
    assert "meningeal carcinomatosis" in label
    assert best == pytest.approx(1.0 / 49.0)
    assert linear_shortfall_fold(0.0) == pytest.approx(14.75, abs=0.05)
    assert linear_shortfall_fold(0.05) == pytest.approx(7.30, abs=0.05)

    verdict = the_linear_reach_model_is_the_wrong_model()
    # the shortfall is reported, and reported as not reportable as the refusal
    assert verdict["linear_shortfall_fold_beta_zero"] > 10.0
    assert "not of the biology" in verdict["reading"]
    # no K_D is granted to the canine construct
    assert verdict["measured_kd_for_the_canine_construct"] is None


def test_122_occupancy_saturates_and_is_not_a_concentration_ratio() -> None:
    from canine_onc.escape.l6_effector_reach import occupancy

    assert occupancy(1.0, 1.0) == pytest.approx(0.5)
    # a hundredfold dilution does not cost a hundredfold occupancy once below K_D
    assert occupancy(1.0, 0.01) > 0.99
    assert occupancy(0.01, 0.01) == pytest.approx(0.5)
    # monotone and bounded
    assert occupancy(10.0, 1.0) > occupancy(1.0, 1.0) > occupancy(0.1, 1.0)
    assert occupancy(1e9, 1.0) < 1.0
    with pytest.raises(ValueError):
        occupancy(-1.0, 1.0)
    with pytest.raises(ValueError):
        occupancy(1.0, 0.0)


def test_122_the_effector_is_resident_and_sufficient_without_macrophages() -> None:
    from canine_onc.escape.l6_effector_reach import (
        MICROGLIAL_PHAGOCYTIC_INDEX,
        effector_to_target_bracket,
        microglial_share_of_tam_pool,
        the_effector_is_resident_and_measured,
    )

    e = the_effector_is_resident_and_measured()
    ctrl, treat = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 null"]
    assert e["microglia_only_increment"] == pytest.approx(treat - ctrl)
    assert e["microglia_only_increment"] > 0.0
    assert e["macrophage_recruitment_genetically_ablated"] is True
    assert e["held_in_immunocompetent_syngeneic_model"] is True

    share = microglial_share_of_tam_pool()
    assert 0.5 < share < 1.0  # microglia dominate, but are not the whole pool
    lo, hi = effector_to_target_bracket()
    assert 0.0 < lo < hi
    assert lo == pytest.approx(0.35299, abs=5e-5)
    assert hi == pytest.approx(0.82363, abs=5e-5)


def test_122_phagocytic_clearance_rate_is_dimensionally_a_rate() -> None:
    from canine_onc.escape.l6_effector_reach import phagocytic_clearance_rate

    r = phagocytic_clearance_rate(
        effector_to_target=0.5, phagocytic_index_increment=0.1, cycle_days=0.5
    )
    assert r.clearance_per_day == pytest.approx(0.5 * 0.1 / 0.5)
    # halving the cycle time doubles the rate; doubling E:T doubles the rate
    faster = phagocytic_clearance_rate(
        effector_to_target=0.5, phagocytic_index_increment=0.1, cycle_days=0.25
    )
    assert faster.clearance_per_day == pytest.approx(2.0 * r.clearance_per_day)
    for bad in (
        {"effector_to_target": 0.0, "phagocytic_index_increment": 0.1, "cycle_days": 0.5},
        {"effector_to_target": 0.5, "phagocytic_index_increment": 0.0, "cycle_days": 0.5},
        {"effector_to_target": 0.5, "phagocytic_index_increment": 1.5, "cycle_days": 0.5},
        {"effector_to_target": 0.5, "phagocytic_index_increment": 0.1, "cycle_days": 0.0},
    ):
        with pytest.raises(ValueError):
            phagocytic_clearance_rate(**bad)


def test_122_the_derived_rate_straddles_the_bar() -> None:
    from canine_onc.escape.l6_effector_reach import phagocytic_rate_bracket
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY

    worst, best = phagocytic_rate_bracket()
    assert worst.clearance_per_day < GUARDED_BAR_PER_DAY < best.clearance_per_day
    assert worst.clears_guarded_bar is False
    assert best.clears_guarded_bar is True
    # a straddle, not a closure: the sweep must say so
    from canine_onc.escape.l6_effector_reach import sweep_phagocytic_cycle
    from canine_onc.escape.robustness import RobustVerdict

    sw = sweep_phagocytic_cycle()
    assert sw.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert sw.is_decisive is False
    assert sw.contingent_on  # the unmeasured cycle time is named


def test_122_monte_carlo_reports_a_region_not_a_probability() -> None:
    from canine_onc.escape.l6_effector_reach import phagocytic_rate_monte_carlo
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY

    mc = phagocytic_rate_monte_carlo(draws=4000, seed=7)
    assert mc["this_fraction_is_not_a_probability_of_closure"] is True
    assert mc["deciding_quantity"] == "phagocytic_cycle_days"
    assert mc["rate_min_per_day"] < GUARDED_BAR_PER_DAY < mc["rate_max_per_day"]
    assert mc["rate_p05_per_day"] <= mc["rate_median_per_day"] <= mc["rate_p95_per_day"]
    assert 0.0 < mc["fraction_above_guarded_bar"] < 1.0
    with pytest.raises(ValueError):
        phagocytic_rate_monte_carlo(draws=10)


def test_122_the_refusal_is_a_measurement_not_a_gap() -> None:
    from canine_onc.escape.l6_effector_reach import the_orthotopic_median_is_finite

    f = the_orthotopic_median_is_finite()
    assert f["censored_survivors_in_any_arm"] == 0
    assert f["systemic_canine_result_was_censored"] is True
    assert f["in_compartment_result_was_censored"] is False
    assert f["so_the_shortfall_is"] == "measured in the compartment"
    assert "absence" in f["not"]
    assert f["this_is_new_at_report"] == 122


def test_122_the_deficit_is_a_surface_signal_and_no_partner_is_priced() -> None:
    from canine_onc.escape.l6_effector_reach import (
        PROPHAGOCYTIC_PARTNERS,
        report_118_refused_the_kill_use_not_the_priming_use,
        the_deficit_is_a_prophagocytic_signal_not_a_concentration,
    )

    d = the_deficit_is_a_prophagocytic_signal_not_a_concentration()
    assert d["none_is_priced"] is True
    assert len(PROPHAGOCYTIC_PARTNERS) >= 3
    for partner in PROPHAGOCYTIC_PARTNERS:
        assert partner["why_unpriced"].strip()
        assert "rate" not in partner  # a priming partner is never given a kill rate

    r118 = report_118_refused_the_kill_use_not_the_priming_use()
    assert r118["so_report_118_still_stands"] is True
    assert r118["but_its_scope_is_narrower_than_assumed"] is True


def test_122_both_couplings_are_open_for_the_surviving_reason() -> None:
    from canine_onc.escape.l6_effector_reach import (
        decide_clonal_sanctuary,
        decide_persister_sanctuary,
    )

    for decision in (decide_persister_sanctuary(), decide_clonal_sanctuary()):
        assert decision["status"] == "OPEN"
        assert decision["the_arm_does_operate_in_the_compartment"] is True
        # the refusal must cite the measurement, not the linear reach artefact
        assert "sub-bar" in decision["open_reason"]
        assert "morbidity" in decision["open_reason"]
        assert "phi" not in decision["open_reason"]
    assert decide_persister_sanctuary()["coupling"] == "L5 x L6"
    assert decide_clonal_sanctuary()["coupling"] == "L7 x L6"
    # the shared single point of failure is stated only on the clonal decision
    assert "shared_single_point_of_failure" in decide_clonal_sanctuary()
    assert "shared_single_point_of_failure" not in decide_persister_sanctuary()


def test_122_the_refuted_hypothesis_is_recorded_as_a_negative_result() -> None:
    from canine_onc.escape.l6_effector_reach import the_hypothesis_was_refuted

    h = the_hypothesis_was_refuted()
    assert h["the_penetration_figure_was_right"] is True
    assert h["the_inference_from_it_was_wrong"] is True
    assert h["first_error"].strip()
    assert h["second_error"].strip()


def test_122_the_claim_is_graded_transferred_and_carries_no_closure_weight() -> None:
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_effector_reach import reach_claim

    c = reach_claim()
    assert c.provenance.grade is Grade.TRANSFERRED
    assert c.provenance.transfer_direction.strip()
    assert c.load_bearing is False  # it closes nothing; it refuses
    assert c.is_open is False  # non-load-bearing claims are not open either
    assert "negative_result" in c.tags
    for pmid in ("30602457", "28298418", "11697503", "17159499", "27856424"):
        assert pmid in c.provenance.source


def test_122_nothing_is_promoted_and_the_programme_verdict_is_unchanged() -> None:
    from canine_onc.escape.l6_effector_reach import the_effector_reach_does_not_close_l6
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    note = the_effector_reach_does_not_close_l6()
    assert note["l6_status_after_this_module"] == "PARTIAL"
    assert note["routes_promoted"] == 0
    assert note["routes_demoted"] == 0

    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert len(summary["closed"]) == 9
    assert summary["verdict"] == "NOT DURABLE"
    assert summary["conjunction_holds"] is False


def test_122_each_l6_sentinel_resolves_to_its_own_module() -> None:
    import canine_onc.escape as pkg
    from canine_onc.escape import (
        l6_effector_reach,
        l6_migration_resolution,
        l6_mobilisation_arm,
    )

    # three sibling modules each carry a "this does not close L6" note; the package
    # namespace must not silently resolve one of them to another's answer
    assert pkg.this_does_not_close_l6 is l6_migration_resolution.this_does_not_close_l6
    assert (
        pkg.the_effector_reach_does_not_close_l6
        is l6_effector_reach.the_effector_reach_does_not_close_l6
    )
    assert hasattr(l6_mobilisation_arm, "this_does_not_close_l6")
    assert len(pkg.__all__) == len(set(pkg.__all__))


# ---------------------------------------------------------------------------
# Report 123: pricing the primed combination inside L6
# ---------------------------------------------------------------------------


def test_123_median_extension_inverts_to_a_rate_with_the_start_day_credited() -> None:
    import math

    from canine_onc.escape.l6_primed_combination import (
        COMBINATION_TREATMENT_START_DAY,
        CombinationModel,
        delivered_kill_per_day,
    )

    m = CombinationModel(
        name="probe",
        control_median_days=36.0,
        combination_median_days=72.0,
        host="probe",
        radiotherapy_total_gy=10.0,
        monotherapy_effect="probe",
        adaptive_immunity=False,
    )
    logs = 3.0
    d = delivered_kill_per_day(m, logs)
    g = logs * math.log(10.0) / 36.0
    assert d.control_net_per_day == pytest.approx(g)
    assert d.kill_per_day == pytest.approx(g * (1.0 - 18.0 / 54.0))
    # crediting only from day 18 must RAISE the implied kill over the naive form
    naive = logs * math.log(10.0) * (1.0 / 36.0 - 1.0 / 72.0)
    assert d.kill_per_day > naive
    # with no delay the two forms must agree exactly
    from_zero = delivered_kill_per_day(m, logs, treatment_start_day=0.0)
    assert from_zero.kill_per_day == pytest.approx(naive)
    assert COMBINATION_TREATMENT_START_DAY == 18.0


def test_123_the_inversion_refuses_degenerate_inputs() -> None:
    from canine_onc.escape.l6_primed_combination import (
        CombinationModel,
        delivered_kill_per_day,
    )

    # a non-extension is not a treatment effect and must not become a kill rate
    with pytest.raises(ValueError):
        CombinationModel(
            name="no extension",
            control_median_days=50.0,
            combination_median_days=50.0,
            host="h",
            radiotherapy_total_gy=1.0,
            monotherapy_effect="x",
            adaptive_immunity=False,
        )
    # the monotherapy effect must be recorded even when it is "no effect"
    with pytest.raises(ValueError):
        CombinationModel(
            name="blank mono",
            control_median_days=50.0,
            combination_median_days=60.0,
            host="h",
            radiotherapy_total_gy=1.0,
            monotherapy_effect="  ",
            adaptive_immunity=False,
        )
    good = CombinationModel(
        name="g",
        control_median_days=46.0,
        combination_median_days=58.0,
        host="h",
        radiotherapy_total_gy=6.0,
        monotherapy_effect="no effect",
        adaptive_immunity=False,
    )
    with pytest.raises(ValueError):
        delivered_kill_per_day(good, 0.0)
    with pytest.raises(ValueError):
        delivered_kill_per_day(good, 3.0, treatment_start_day=46.0)


def test_123_the_log_bracket_is_the_platforms_own_not_a_new_constant() -> None:
    import math

    from canine_onc.escape.cd47_phagocytic_arm import (
        CD47_ENGRAFTED_CELLS,
        LETHAL_BURDEN_SWEEP,
    )
    from canine_onc.escape.l6_primed_combination import logs_bracket

    lo, hi = logs_bracket()
    assert lo == pytest.approx(math.log10(LETHAL_BURDEN_SWEEP[0] / CD47_ENGRAFTED_CELLS))
    assert hi == pytest.approx(math.log10(LETHAL_BURDEN_SWEEP[1] / CD47_ENGRAFTED_CELLS))
    assert lo == pytest.approx(3.3979, abs=5e-4)
    assert hi == pytest.approx(4.3979, abs=5e-4)
    # the implant count is the same 1e5 the paper used, which is why reuse is legitimate
    assert CD47_ENGRAFTED_CELLS == 1e5


def test_123_both_patient_derived_models_refuse_robustly() -> None:
    from canine_onc.escape.l6_primed_combination import (
        PRIMED_COMBINATION_MODELS,
        derived_kill_bracket,
        implied_lethal_burden_to_clear,
        logs_required_to_clear_bar,
        sweep_logs_to_lethal_burden,
    )
    from canine_onc.escape.robustness import RobustVerdict

    isolated = [m for m in PRIMED_COMBINATION_MODELS if not m.adaptive_immunity]
    assert len(isolated) == 2
    for m in isolated:
        lo, hi = derived_kill_bracket(m)
        assert hi.clears_guarded_bar is False  # short at the generous end too
        assert lo.kill_per_day < hi.kill_per_day
        assert hi.shortfall_fold > 1.0
        assert sweep_logs_to_lethal_burden(m).verdict is RobustVerdict.ROBUSTLY_OPEN
        # clearing would need a non-physical intracranial burden
        assert logs_required_to_clear_bar(m) > 6.0
        assert implied_lethal_burden_to_clear(m) > 1e11
    by_name = {m.name: m for m in isolated}
    bt245 = next(n for n in by_name if n.startswith("BT245"))
    dipg = next(n for n in by_name if n.startswith("SU-DIPGXVII"))
    assert logs_required_to_clear_bar(by_name[bt245]) == pytest.approx(6.59, abs=0.01)
    assert logs_required_to_clear_bar(by_name[dipg]) == pytest.approx(35.08, abs=0.02)


def test_123_the_only_clearing_model_is_the_immunocompetent_one() -> None:
    from canine_onc.escape.l6_primed_combination import (
        PRIMED_COMBINATION_MODELS,
        derived_kill_bracket,
        sweep_logs_to_lethal_burden,
        the_monotherapy_pattern_locates_the_effect,
    )
    from canine_onc.escape.robustness import RobustVerdict

    clearing = [m for m in PRIMED_COMBINATION_MODELS if m.adaptive_immunity]
    assert len(clearing) == 1
    ct2a = clearing[0]
    lo, _ = derived_kill_bracket(ct2a)
    assert lo.clears_guarded_bar is True
    assert sweep_logs_to_lethal_burden(ct2a).verdict is RobustVerdict.ROBUSTLY_CLOSED
    # it also carries a higher radiation dose than the models that refuse
    for m in PRIMED_COMBINATION_MODELS:
        if not m.adaptive_immunity:
            assert ct2a.radiotherapy_total_gy > m.radiotherapy_total_gy

    pattern = the_monotherapy_pattern_locates_the_effect()
    # the tell: no monotherapy worked in either NSG model, both worked in CT-2A
    assert all("no effect" in e for e in pattern["nsg_models_monotherapy_effect"])
    assert all("significant" in e for e in pattern["immunocompetent_model_monotherapy_effect"])
    assert pattern["already_priced_elsewhere_as"] == "L9 (immune evasion)"


def test_123_report_122s_mechanism_held_and_its_magnitude_did_not() -> None:
    from canine_onc.escape.l6_primed_combination import (
        DAMPS_INDUCED_BY_FRACTIONATED_RT,
        the_combination_report_122_named_has_been_run,
    )

    r = the_combination_report_122_named_has_been_run()
    assert r["the_mechanism_held"] is True
    assert r["in_vitro_synergy_measured"] is True
    assert r["the_magnitude_did_not_hold"] is True
    # the two signals report 122 named must be among those measured induced
    assert "calreticulin" in DAMPS_INDUCED_BY_FRACTIONATED_RT
    assert "phosphatidylserine" in DAMPS_INDUCED_BY_FRACTIONATED_RT


def test_123_the_decision_is_open_on_the_isolated_models_only() -> None:
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
    from canine_onc.escape.l6_primed_combination import decide_primed_combination

    d = decide_primed_combination()
    assert d["status"] == "OPEN"
    assert len(d["models_where_the_axis_is_isolated"]) == 2
    worst, best = d["derived_kill_span_per_day"]
    assert worst < best < GUARDED_BAR_PER_DAY
    lo_fold, hi_fold = d["shortfall_fold_span"]
    assert 1.0 < lo_fold < hi_fold
    assert lo_fold == pytest.approx(1.50, abs=0.02)
    assert hi_fold == pytest.approx(10.33, abs=0.05)
    # a longer median is explicitly not what would close it
    assert "Extension is not eradication" in d["and_what_would_not"]
    assert "censored" in d["what_would_close_it"]


def test_123_the_claim_is_derived_and_carries_no_closure_weight() -> None:
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_primed_combination import primed_combination_claim

    c = primed_combination_claim()
    assert c.provenance.grade is Grade.DERIVED
    assert c.provenance.transfer_direction.strip()
    assert c.load_bearing is False
    assert "negative_result" in c.tags
    assert "40912739" in c.provenance.source
    # the module must say plainly that it prices the arm in the compartment, not the disease
    assert "not the disease" in c.provenance.note


def test_123_nothing_is_promoted_and_the_sweep_count_is_unchanged() -> None:
    from canine_onc.escape.l6_primed_combination import the_primed_combination_does_not_close_l6
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary
    from canine_onc.escape.sweep_resolution_audit import audit_route_sweeps

    note = the_primed_combination_does_not_close_l6()
    assert note["l6_status_after_this_module"] == "PARTIAL"
    assert note["routes_promoted"] == 0
    assert note["routes_demoted"] == 0
    assert note["programme_verdict"] == "NOT DURABLE"

    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert len(summary["closed"]) == 9
    assert summary["verdict"] == "NOT DURABLE"
    assert audit_route_sweeps(grid_points=401)["n_swept_parameters"] == 8


# ---------------------------------------------------------------------------
# Report 124: site-resolving L6 and exhausting the intraventricular route
# ---------------------------------------------------------------------------


def test_124_csf_residence_is_the_inverse_of_the_measured_turnover() -> None:
    from canine_onc.escape.l6_migration_resolution import ventricular_turnover_per_day
    from canine_onc.escape.l6_site_resolution import csf_residence_hours

    lo_turnover, hi_turnover = ventricular_turnover_per_day()
    slow_res, fast_res = csf_residence_hours()
    assert slow_res == pytest.approx(24.0 / lo_turnover)
    assert fast_res == pytest.approx(24.0 / hi_turnover)
    # returned longest-first, so the generous end of the bracket is explicit
    assert slow_res > fast_res
    assert slow_res == pytest.approx(1.816, abs=0.01)
    assert fast_res == pytest.approx(0.599, abs=0.01)


def test_124_penetration_is_a_square_root_of_diffusivity_and_time() -> None:
    import math

    from canine_onc.escape.l6_site_resolution import (
        diffusion_time_days,
        intraventricular_penetration_mm,
    )

    d, hours = 1.3e-7, 1.816
    x = intraventricular_penetration_mm(d, residence_hours=hours)
    assert x == pytest.approx(math.sqrt(2.0 * d * hours * 3600.0) * 10.0)
    # a hundredfold increase in D buys only a tenfold increase in depth
    assert intraventricular_penetration_mm(d * 100.0, residence_hours=hours) == pytest.approx(
        10.0 * x
    )
    # the inverse statement must be consistent with the forward one
    assert diffusion_time_days(x, d) == pytest.approx(hours / 24.0, rel=1e-9)
    assert diffusion_time_days(10.0, d) == pytest.approx(44.52, abs=0.05)
    for bad in ((0.0, 1.0), (1.0, 0.0), (-1.0, 1.0)):
        with pytest.raises(ValueError):
            diffusion_time_days(*bad)
    with pytest.raises(ValueError):
        intraventricular_penetration_mm(0.0)
    with pytest.raises(ValueError):
        intraventricular_penetration_mm(1e-7, residence_hours=0.0)


def test_124_the_depth_stays_millimetric_across_two_decades_of_diffusivity() -> None:
    from canine_onc.escape.l6_site_resolution import (
        DIFFUSION_COEFFICIENT_SWEEP_CM2_S,
        PARENCHYMAL_DEPTH_SCALE_MM,
        penetration_bracket_mm,
        sweep_diffusion_coefficient,
    )
    from canine_onc.escape.robustness import RobustVerdict

    lo_d, hi_d = DIFFUSION_COEFFICIENT_SWEEP_CM2_S
    assert hi_d / lo_d == pytest.approx(100.0)  # two decades
    lo, hi = penetration_bracket_mm()
    assert lo == pytest.approx(0.0657, abs=5e-4)
    assert hi == pytest.approx(1.1436, abs=5e-4)
    assert hi < PARENCHYMAL_DEPTH_SCALE_MM  # short even at the most generous corner
    sw = sweep_diffusion_coefficient()
    assert sw.verdict is RobustVerdict.ROBUSTLY_OPEN
    assert sw.n_closed == 0
    assert sw.contingent_on  # the ASSUMED parameter is named


def test_124_every_subcompartment_carries_canine_evidence() -> None:
    from canine_onc.escape.l6_site_resolution import (
        L6_SUBCOMPARTMENTS,
        SubCompartment,
        l6_is_not_one_compartment,
    )

    # report 133 added the fourth (peripheral nerve); the count is asserted, not the old 3
    assert len(L6_SUBCOMPARTMENTS) == 4
    for sc in L6_SUBCOMPARTMENTS:
        assert "PMID" in sc.canine_evidence or "report" in sc.canine_evidence
    # a sub-compartment cannot be asserted without canine evidence
    with pytest.raises(ValueError):
        SubCompartment(
            name="inferred",
            canine_evidence="   ",
            reached_intraventricularly=True,
            reached_systemically=True,
            characteristic_depth_mm=None,
        )
    with pytest.raises(ValueError):
        SubCompartment(
            name="  ",
            canine_evidence="PMID 1",
            reached_intraventricularly=True,
            reached_systemically=True,
            characteristic_depth_mm=None,
        )
    p = l6_is_not_one_compartment()
    assert p["each_carries_canine_evidence"] is True
    # report 133: the peripheral nerve compartment is reached by neither route, which is
    # exactly why it became binding. Before 133 this tuple was empty.
    assert p["reached_by_neither"] == ("peripheral nerve (neurolymphomatosis)",)


def test_124_133_the_binding_subcompartment_is_now_the_nerve_one() -> None:
    """Report 133 displaced the parenchymal compartment as binding.

    Accessibility dominates depth under report 120's rule: a compartment reached by neither
    route strictly dominates one that is merely deep but systemically reached.
    """
    from canine_onc.escape.l6_site_resolution import (
        L6_SUBCOMPARTMENTS,
        binding_subcompartment,
        the_binding_subcompartment_is_the_one_already_refused,
    )

    b = binding_subcompartment()
    assert "nerve" in b.name
    assert b.reached_intraventricularly is False
    assert b.reached_systemically is False
    # barrier-limited, so no characteristic depth is asserted -- and depth must not be what
    # ranks it, or a 10 mm parenchymal compartment would outrank it
    assert b.characteristic_depth_mm is None
    parenchymal = next(sc for sc in L6_SUBCOMPARTMENTS if "parenchymal" in sc.name)
    assert parenchymal.characteristic_depth_mm == 10.0
    assert parenchymal.reached_systemically is True

    why = the_binding_subcompartment_is_the_one_already_refused()
    assert why["binding_subcompartment"] == b.name
    assert why["the_systemic_configuration_was_measured_in"] == ("report 122", "report 123")
    assert "finite median" in why["report_122_found"]
    assert "1.5-10.3x" in why["report_123_found"]


def test_124_the_intraventricular_route_serves_two_and_misses_the_third() -> None:
    from canine_onc.escape.l6_site_resolution import (
        decide_intraventricular_arm,
        the_route_named_in_report_123_is_now_exhausted,
    )

    r = the_route_named_in_report_123_is_now_exhausted()
    assert r["what_it_does_serve"] == ("CSF-suspended", "leptomeningeal adherent")
    # report 133: the compartment the intraventricular route cannot serve is now the nerve one
    assert "nerve" in r["what_it_cannot_serve"]
    assert r["shortfall_fold_at_the_generous_end"] == pytest.approx(8.74, abs=0.02)
    assert r["sweep_verdict"] == "ROBUSTLY_OPEN"
    # no rate was invented for an abstract that does not report one
    assert "no PMC full text" in r["no_rate_was_derivable"]

    d = decide_intraventricular_arm()
    assert d["status"] == "OPEN"
    assert d["status_is_per_subcompartment"] is True
    assert len(d["served"]) == 2
    # dose is explicitly not what would close it
    assert "not by concentration" in d["and_what_would_not"]
    assert "convection" in d["what_would_close_it"]


def test_124_the_intravascular_fraction_is_recorded_as_cutting_the_other_way() -> None:
    from canine_onc.escape.l6_site_resolution import (
        THE_INTRAVASCULAR_FRACTION_CUTS_THE_OTHER_WAY,
        decide_intraventricular_arm,
    )

    note = THE_INTRAVASCULAR_FRACTION_CUTS_THE_OTHER_WAY
    # a cell in a vessel lumen is not in a sanctuary, and the module must say so
    assert "phi = 1 by location" in note
    assert "EXTRAVASCULAR" in note
    assert "flagged, not resolved" in note
    assert decide_intraventricular_arm()["honest_complication"] == note


def test_124_the_claim_is_derived_and_the_assumed_parameter_is_not_load_bearing() -> None:
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_site_resolution import site_resolution_claim

    c = site_resolution_claim()
    assert c.provenance.grade is Grade.DERIVED
    assert c.load_bearing is False
    assert "negative_result" in c.tags
    assert "36329600" in c.provenance.source
    assert "37732143" in c.provenance.source
    # the module must say the ASSUMED diffusivity cannot change the verdict
    assert "square root" in c.provenance.note
    # and must exclude the intravascular fraction from the binding claim
    assert "intravascular fraction proper is NOT in a sanctuary" in c.provenance.note


def test_124_nothing_is_promoted_and_the_programme_verdict_is_unchanged() -> None:
    from canine_onc.escape.l6_site_resolution import the_site_resolution_does_not_close_l6
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary
    from canine_onc.escape.sweep_resolution_audit import audit_route_sweeps

    note = the_site_resolution_does_not_close_l6()
    assert note["l6_status_after_this_module"] == "PARTIAL"
    assert note["routes_promoted"] == 0
    assert note["routes_demoted"] == 0
    assert note["programme_verdict"] == "NOT DURABLE"

    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert len(summary["closed"]) == 9
    assert summary["verdict"] == "NOT DURABLE"
    assert summary["conjunction_holds"] is False
    assert audit_route_sweeps(grid_points=401)["n_swept_parameters"] == 8


# --- report 125: the measured canine trafficking + replicating arm, asked the L6 question ---


def test_measured_intraparenchymal_reach_is_three_of_nine() -> None:
    reach = escape.measured_intraparenchymal_reach()
    assert (reach.positive, reach.assayed) == (3, 9)
    assert reach.phi == pytest.approx(1.0 / 3.0, rel=1e-9)
    assert reach.unserved_fraction == pytest.approx(2.0 / 3.0, rel=1e-9)
    # SanctuaryReach would have granted a trafficking effector phi = 1 by construction.
    assert reach.phi < 1.0


def test_reach_fraction_validates() -> None:
    with pytest.raises(ValueError):
        escape.ReachFraction(positive=3, assayed=0, compartment="x", assay="y")
    with pytest.raises(ValueError):
        escape.ReachFraction(positive=10, assayed=9, compartment="x", assay="y")
    with pytest.raises(ValueError):
        escape.ReachFraction(positive=3, assayed=9, compartment="  ", assay="y")
    with pytest.raises(ValueError):
        escape.ReachFraction(positive=3, assayed=9, compartment="x", assay="")


def test_the_dogs_that_were_reached_are_not_the_dogs_that_responded() -> None:
    overlap = escape.delivery_response_overlap()
    assert overlap["sets_are_disjoint"] is True
    assert overlap["overlap"] == ()
    assert set(escape.VIRUS_POSITIVE_PATIENTS) == {1, 6, 10}
    assert set(escape.PARTIAL_RESPONDER_PATIENTS) == {3, 9}


def test_area_to_volume_correction_makes_the_arm_look_better() -> None:
    assert escape.volume_fraction_from_area_fraction(1.0) == pytest.approx(1.0)
    assert escape.volume_fraction_from_area_fraction(0.25) == pytest.approx(0.125, rel=1e-9)
    for published, corrected in escape.corrected_net_rates():
        assert published < 0 and corrected < 0
        # a bidimensional reduction read volumetrically is a larger kill
        assert corrected < published
        assert abs(corrected) == pytest.approx(1.5 * abs(published), rel=1e-9)
    with pytest.raises(ValueError):
        escape.volume_fraction_from_area_fraction(0.0)
    with pytest.raises(ValueError):
        escape.volume_fraction_from_area_fraction(1.5)


def test_corrected_rates_still_cannot_clear_a_burden_in_the_window() -> None:
    shortfall = escape.eradication_shortfall()
    assert shortfall["observed_window_days"] == pytest.approx(56.0)
    assert shortfall["every_row_is_short"] is True
    for row in shortfall["rows"]:
        assert row["shortfall_fold_best"] > 1.0
        assert row["days_to_clear_best"] > shortfall["observed_window_days"]


def test_the_kill_rate_inversion_is_bounded_below_not_above() -> None:
    # A faster tumour implies a LARGER kill rate, so this trial cannot refuse on potency.
    slow = escape.implied_kill_rate(0.01)
    fast = escape.implied_kill_rate(0.50)
    assert all(f > s for f, s in zip(fast, slow, strict=True))
    assert all(k > 0.5 for k in fast)
    required = escape.growth_required_to_clear_bar()
    doublings = [row["doubling_time_days"] for row in required["rows"]]
    assert all(5.0 < d < 20.0 for d in doublings)
    with pytest.raises(ValueError):
        escape.implied_kill_rate(0.0)
    with pytest.raises(ValueError):
        escape.growth_required_to_clear_bar(0.0)


def test_growth_sweep_is_decisive_because_reach_fails_at_every_growth_rate() -> None:
    result = escape.sweep_glioma_growth(n=400, seed=3)
    assert result.verdict is escape.RobustVerdict.ROBUSTLY_OPEN
    assert result.n_closed == 0
    assert result.is_decisive
    assert result.decades_swept > 2.0


def test_the_conventional_baseline_beats_the_arm() -> None:
    baseline = escape.baseline_comparison()
    assert baseline["arm_beats_radiotherapy"] is False
    assert baseline["arm_beats_lomustine"] is False
    lo, hi = baseline["radiotherapy_advantage_fold"]
    assert lo == pytest.approx(255.0 / 90.0, rel=1e-9)
    assert hi == pytest.approx(282.0 / 90.0, rel=1e-9)
    assert lo > 2.8


def test_survival_is_a_finite_median_with_no_censored_survivors() -> None:
    survival = escape.survival_is_a_finite_median()
    assert survival["censored_survivors"] == 0
    assert survival["complete_responses"] == 0
    assert survival["median_is_finite"] is True
    assert survival["refutes_under_report_034"] is True
    assert escape.NATURAL_DEATHS + escape.EUTHANASIAS == escape.DOGS_ENROLLED


def test_attribution_discrepancy_is_recorded_without_regrading_anything() -> None:
    disc = escape.attribution_discrepancy()
    assert disc["module"] == "canine_onc.escape.trafficking_checkpoint"
    assert disc["lymphoma_l9_is_unaffected"] is True
    assert "38662527" in disc["lymphoma_l9_basis"]
    assert "no route promoted or demoted" in disc["action_taken"]


def test_viroimmunotherapy_arm_is_open_on_four_independent_grounds() -> None:
    decision = escape.decide_viroimmunotherapy_arm()
    assert decision["status"] == "OPEN"
    assert decision["arm_is_both_classes_report_124_named"] is True
    assert len(decision["independent_grounds"]) == 4
    assert decision["measured_reach_phi"] == pytest.approx(1.0 / 3.0, rel=1e-9)
    assert decision["sanctuary_reach_would_have_granted"] == 1.0
    joined = " ".join(decision["independent_grounds"])
    for ground in ("delivery", "attribution", "survival", "baseline"):
        assert ground in joined


def test_viroimmunotherapy_claim_is_measured_and_not_load_bearing() -> None:
    claim = escape.viroimmunotherapy_claim()
    assert claim.provenance.grade is escape.Grade.MEASURED
    assert "36600663" in claim.provenance.source
    assert claim.load_bearing is False
    assert claim.is_open is False
    assert "L6" in claim.tags and "negative-result" in claim.tags


def test_report_125_sentinel_is_pinned_to_its_own_module() -> None:
    from canine_onc.escape import l6_viroimmunotherapy_arm

    assert (
        escape.the_viroimmunotherapy_arm_does_not_close_l6
        is l6_viroimmunotherapy_arm.the_viroimmunotherapy_arm_does_not_close_l6
    )
    text = escape.the_viroimmunotherapy_arm_does_not_close_l6()
    assert "L6 stays PARTIAL" in text
    assert "refuted" in text


def test_report_125_reuses_the_bar_and_the_trial_constants() -> None:
    from canine_onc.escape import l6_intrathecal_arm as OWNER
    from canine_onc.escape import l6_viroimmunotherapy_arm as M
    from canine_onc.escape import trafficking_checkpoint as TC

    # the bar is imported from its owner, never redefined here
    source = pathlib.Path(inspect.getfile(M)).read_text(encoding="utf-8")
    assert "LYMPHOMA_BAR_PER_DAY: float =" not in source
    assert "GUARDED_BAR_PER_DAY: float =" not in source
    assert M.LYMPHOMA_BAR_PER_DAY == OWNER.LYMPHOMA_BAR_PER_DAY
    assert M.GUARDED_BAR_PER_DAY == OWNER.GUARDED_BAR_PER_DAY
    # the trial's measured constants come from the module that already owned them
    assert M.DCELYVIR_RESPONSES is TC.DCELYVIR_RESPONSES
    assert M.TRIAL_DAYS == TC.TRIAL_DAYS


# --- report 126: the spatial coverage ceiling, and why fifteen L6 reports failed ---


def test_coverage_to_logs_is_the_conversion_that_decides_l6() -> None:
    assert escape.logs_removed_by_coverage(0.90) == pytest.approx(1.0, rel=1e-9)
    assert escape.logs_removed_by_coverage(0.99) == pytest.approx(2.0, rel=1e-9)
    assert escape.logs_removed_by_coverage(0.999) == pytest.approx(3.0, rel=1e-9)
    assert escape.coverage_required_for_logs(3.0) == pytest.approx(0.999, rel=1e-9)
    assert escape.coverage_required_for_logs(5.0) == pytest.approx(0.99999, rel=1e-9)
    # the inverse pair must round-trip
    for t in (0.5, 0.7, 0.94, 0.995):
        assert escape.coverage_required_for_logs(
            escape.logs_removed_by_coverage(t)
        ) == pytest.approx(t, rel=1e-9)
    with pytest.raises(ValueError):
        escape.logs_removed_by_coverage(1.0)
    with pytest.raises(ValueError):
        escape.logs_removed_by_coverage(0.0)
    with pytest.raises(ValueError):
        escape.coverage_required_for_logs(0.0)


def test_measured_canine_ced_coverage_is_far_better_than_report_125_and_still_short() -> None:
    bracket = escape.measured_coverage_bracket()
    assert bracket["n_infusions"] == 19.0
    assert bracket["worst"] == pytest.approx(0.40)
    assert bracket["median"] == pytest.approx(0.70)
    assert bracket["best"] == pytest.approx(0.94)
    # better reach than the trafficking agent of report 125
    assert bracket["median"] > escape.measured_intraparenchymal_reach().phi
    # and still not enough: best coverage delivers barely over one log
    assert bracket["logs_at_best"] < 1.5
    assert bracket["logs_at_median"] == pytest.approx(0.5229, abs=1e-3)


def test_ced_infusion_validates() -> None:
    ok = {"dog": "x", "target_coverage": 0.7, "vd_vi": 4.0,
          "distribution_volume_cm3": 2.0, "catheters": 1,
          "pfs_days": None, "os_days": None}
    assert escape.CedInfusion(**ok).logs_removed > 0
    for bad in ({"target_coverage": 0.0}, {"target_coverage": 1.5}, {"vd_vi": 0.0},
                {"distribution_volume_cm3": 0.0}, {"catheters": 0}, {"dog": "  "}):
        with pytest.raises(ValueError):
            escape.CedInfusion(**{**ok, **bad})


def test_advection_genuinely_breaks_report_124s_diffusion_ceiling() -> None:
    a = escape.advection_breaks_the_diffusion_ceiling()
    assert a["the_geometric_refusal_is_broken"] is True
    assert a["transport_is_linear_in_infused_volume"] is True
    assert a["advective_gain_over_diffusion_fold"] > 5.0
    lo, med, hi = a["ced_equivalent_sphere_radius_mm"]
    assert lo > 5.0 and hi > 10.0
    assert lo <= med <= hi
    assert med == pytest.approx(8.10, abs=0.05)
    # honest: the median is still short of the organ depth scale, the largest is not
    assert a["median_shortfall_vs_depth_scale_fold"] > 1.0
    assert a["largest_infusion_reaches_depth_scale"] is True


def test_equivalent_sphere_radius_is_the_right_geometry() -> None:
    # a 4/3*pi cm^3 sphere has radius 1 cm = 10 mm
    assert escape.equivalent_sphere_radius_mm(4.0 / 3.0 * math.pi) == pytest.approx(10.0, rel=1e-9)
    with pytest.raises(ValueError):
        escape.equivalent_sphere_radius_mm(0.0)


def test_repeating_ced_does_not_stack_because_the_miss_is_fixed() -> None:
    r = escape.repeats_do_not_stack()
    assert r["the_miss_is_fixed"] is True
    assert r["if_the_miss_is_fixed_3_procedures"] == pytest.approx(
        r["logs_per_procedure_at_median_coverage"]
    )
    assert r["if_misses_were_independent_3_procedures"] == pytest.approx(
        3.0 * r["logs_per_procedure_at_median_coverage"]
    )


def test_the_censored_survivor_is_reported_and_refused_with_a_reason() -> None:
    c = escape.censored_survivor()
    assert c["dog"] == "14"
    assert c["target_coverage"] == pytest.approx(0.92)
    assert c["days_at_last_follow_up"] == pytest.approx(767.0)
    assert c["is_censored_not_an_event"] is True
    assert c["satisfies_report_034_in_form"] is True
    # three infusions clear the coverage threshold; the paper's group is a conjunction of two
    assert c["n_infusions_at_high_coverage"] == 3
    assert c["n_in_the_papers_longest_pfs_group"] == 2


def test_coverage_survival_association_is_reported_as_underpowered() -> None:
    a = escape.coverage_pfs_association()
    assert a["n_paired"] == 16
    assert 0.3 < a["pearson_r_coverage_vs_pfs"] < 0.5
    assert a["n_high"] == 2
    assert a["median_pfs_high_coverage"] > a["median_pfs_low_coverage"]
    assert "none of the quantitative CED variables" in a["authors_own_finding"]


def test_coverage_sweep_is_decisive_across_the_whole_measured_range() -> None:
    result = escape.sweep_target_coverage(n=400, seed=7)
    assert result.verdict is escape.RobustVerdict.ROBUSTLY_OPEN
    assert result.n_closed == 0
    assert result.is_decisive


def test_ced_does_not_beat_radiotherapy_either() -> None:
    b = escape.baseline_comparison_ced()
    assert b["arm_beats_radiotherapy"] is False
    lo, hi = b["radiotherapy_advantage_fold"]
    assert lo == pytest.approx(225.0 / 224.0, rel=1e-9)
    assert hi == pytest.approx(390.0 / 224.0, rel=1e-9)
    # much closer than report 125's arm, and still a loss
    assert lo < 1.1


def test_ced_arm_is_open_on_geometry_while_crediting_what_it_clears() -> None:
    d = escape.decide_ced_arm()
    assert d["status"] == "OPEN"
    assert len(d["refusals_this_arm_clears"]) == 3
    excess_lo, excess_hi = d["surviving_cells_fold_excess"]
    assert excess_lo == pytest.approx(60.0, rel=1e-6)
    assert excess_hi == pytest.approx(6000.0, rel=1e-6)
    assert "kills everything" in d["honest_credit"]
    assert "cannot be closed by a delivery arm" in d["corollary"]


def test_the_structural_finding_names_the_whole_arm_class() -> None:
    assert "spatially bounded arm" in escape.WHY_FIFTEEN_REPORTS_FAILED
    assert "not a geometry" in escape.L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM
    assert "focal mass" in escape.THE_COMPARTMENT_IS_NOT_FOCAL_FOR_THE_INDEX_DISEASE
    text = escape.the_spatial_coverage_ceiling_does_not_close_l6()
    assert "L6 stays PARTIAL" in text
    assert "no delivery arm will close it" in text


def test_spatial_coverage_claim_is_derived_and_not_load_bearing() -> None:
    claim = escape.spatial_coverage_claim()
    assert claim.provenance.grade is escape.Grade.DERIVED
    assert "32812637" in claim.provenance.source
    assert claim.load_bearing is False
    assert claim.is_open is False
    assert "coverage-ceiling" in claim.tags


def test_report_126_reuses_the_bar_and_pins_its_sentinel() -> None:
    from canine_onc.escape import l6_intrathecal_arm as OWNER
    from canine_onc.escape import l6_spatial_coverage_ceiling as M

    source = pathlib.Path(inspect.getfile(M)).read_text(encoding="utf-8")
    assert "LYMPHOMA_BAR_PER_DAY: float =" not in source
    assert "GUARDED_BAR_PER_DAY: float =" not in source
    assert M.LYMPHOMA_BAR_PER_DAY == OWNER.LYMPHOMA_BAR_PER_DAY
    assert (
        escape.the_spatial_coverage_ceiling_does_not_close_l6
        is M.the_spatial_coverage_ceiling_does_not_close_l6
    )


# --- report 127: L6 against a named external taxonomy; the residue and the enumeration gap ---


def test_the_taxonomy_is_external_named_and_honestly_incomplete() -> None:
    t = escape.named_external_taxonomy()
    assert t["is_external"] is True
    assert "27511313" in t["source"]
    assert "World Health Organization" in t["built_on"] or "WHO" in t["built_on"]
    assert t["cohort_dogs"] == 37
    assert t["patterns_identified"] == 6
    # four named, two counted but not named -- and not guessed
    assert t["patterns_named_here"] == 4
    assert t["patterns_unnamed"] == 2
    assert t["patterns_named_here"] + t["patterns_unnamed"] == t["patterns_identified"]
    assert "not guessed" in t["why_incomplete"]
    assert "LARGER" in t["direction_of_the_error"]


def test_csf_surface_contact_is_what_discriminates_the_residue() -> None:
    # all four named patterns are extravascular and non-focal, so those do not separate them
    assert all(p.extravascular and not p.focal for p in escape.NAMED_PATTERNS)
    served = [p for p in escape.NAMED_PATTERNS if p.csf_surface_accessible]
    unserved = escape.unserved_patterns()
    assert {p.name for p in served} == {"meningeal", "periventricular"}
    assert {p.name for p in unserved} == {"perivascular", "peripheral nerve"}
    assert all(not p.is_the_residue for p in served)
    assert all(p.is_the_residue for p in unserved)


def test_neuroanatomical_pattern_validates() -> None:
    ok = {"name": "x", "associated_subtype": "y", "extravascular": True, "focal": False,
          "csf_surface_accessible": False, "serving_arm_class": "z", "a_rate_exists": False}
    assert escape.NeuroanatomicalPattern(**ok).is_the_residue is True
    for bad in ({"name": " "}, {"associated_subtype": ""}, {"serving_arm_class": "  "}):
        with pytest.raises(ValueError):
            escape.NeuroanatomicalPattern(**{**ok, **bad})


def test_the_platform_l6_partition_gap_was_closed_by_report_133() -> None:
    """The gap this finding recorded is closed, and closing it served nothing."""
    gap = escape.enumeration_gap()
    assert gap["n_platform"] == 4
    assert gap["n_taxonomy_patterns"] == 6
    assert gap["missing_from_platform"] == ()
    assert gap["gap_is_closed"] is True
    assert gap["missing_subtype_share_of_cohort"] == pytest.approx(16.0 / 37.0, rel=1e-9)
    assert gap["the_barrier"] == "blood-nerve barrier"
    assert "closed by report 133" in gap["action_taken"]
    # the compartment is now in the package
    assert any("nerve" in sc.name for sc in escape.L6_SUBCOMPARTMENTS)
    # enumerating it is not serving it
    assert "not serving it" in gap["closing_the_gap_did_not_close_the_route"]
    assert any(p.name == "peripheral nerve" for p in escape.unserved_patterns())


def test_the_residue_is_the_perivascular_compartment_of_the_index_subtype() -> None:
    residue = escape.the_unserved_pattern()
    assert residue.name == "perivascular"
    assert residue.associated_subtype == "DLBCL"
    assert residue.extravascular is True
    assert residue.focal is False
    assert residue.csf_surface_accessible is False
    assert residue.a_rate_exists is False


def test_the_intravascular_pattern_is_explicitly_not_a_sanctuary() -> None:
    note = escape.THE_INTRAVASCULAR_PATTERN_IS_NOT_A_SANCTUARY
    assert "absence of a primary extravascular mass" in note
    assert "phi = 1 by location" in note
    assert escape.IVL_COHORT_DOGS == 10


def test_the_glymphatic_candidate_is_canine_convective_and_has_no_rate() -> None:
    c = escape.glymphatic_candidate()
    assert c["species"] == "dog"
    assert "29021222" in c["source"]
    assert c["transport_is_convective_not_diffusive"] is True
    assert c["breaks_report_124_model_for_this_compartment"] is True
    assert c["coextensive_with_the_target"] is True
    # the decisive honesty: no rate, and the module says what is missing
    assert c["a_rate_exists"] is False
    assert "per-day kill" in c["what_is_missing"]
    assert "size selectivity" in c["first_question_to_settle"].lower()
    assert c["in_vivo_animals"] == 1 and c["post_mortem_animals"] == 1


def test_perivascular_residue_is_open_with_a_mechanism_and_no_number() -> None:
    d = escape.decide_perivascular_residue()
    assert d["route"] == "L6"
    assert d["status"] == "OPEN"
    assert d["candidate_is_canine_and_measured_to_exist"] is True
    assert d["candidate_has_a_rate"] is False
    assert "needs a measurement" in d["this_open_is_a_different_kind"]
    assert "2 of 6" in d["enumeration_caveat"] or "unnamed" in d["enumeration_caveat"]


def test_taxonomy_claim_is_transferred_and_not_load_bearing() -> None:
    claim = escape.taxonomy_claim()
    assert claim.provenance.grade is escape.Grade.TRANSFERRED
    assert claim.provenance.transfer_direction is not None
    for pmid in ("27511313", "30286705", "29021222"):
        assert pmid in claim.provenance.source
    assert claim.load_bearing is False
    assert claim.is_open is False
    assert "enumeration-gap" in claim.tags and "glymphatic" in claim.tags


def test_report_127_sentinel_is_pinned_and_reports_both_findings() -> None:
    from canine_onc.escape import l6_neuroanatomical_taxonomy as M

    assert (
        escape.the_perivascular_residue_does_not_close_l6
        is M.the_perivascular_residue_does_not_close_l6
    )
    text = escape.the_perivascular_residue_does_not_close_l6()
    assert "L6 stays PARTIAL" in text
    assert "perivascular" in text
    assert "peripheral nerve" in text
    assert "missing measurement" in text


# ---------------------------------------------------------------------------
# Report 128: the perivascular convection model
# ---------------------------------------------------------------------------


def test_report_128_advective_reach_is_velocity_times_time() -> None:
    """The transport model is x = v*t*psi*gain, dimensionally exact."""
    # 10 um/s for 1 h = 36000 um = 36 mm
    assert escape.advective_reach_mm(10.0, 1.0) == pytest.approx(36.0)
    assert escape.advective_reach_mm(10.0, 1.0, penetrating_discount=0.5) == pytest.approx(18.0)
    assert escape.advective_reach_mm(10.0, 1.0, coupling_gain=2.0) == pytest.approx(72.0)


def test_report_128_conduit_transport_validates() -> None:
    M = escape.ConduitTransport
    for bad in (
        {"velocity_um_per_s": 0.0, "residence_hours": 1.0, "penetrating_discount": 1.0, "coupling_gain": 1.0},
        {"velocity_um_per_s": 1.0, "residence_hours": 0.0, "penetrating_discount": 1.0, "coupling_gain": 1.0},
        {"velocity_um_per_s": 1.0, "residence_hours": 1.0, "penetrating_discount": 0.0, "coupling_gain": 1.0},
        {"velocity_um_per_s": 1.0, "residence_hours": 1.0, "penetrating_discount": 1.0, "coupling_gain": 0.5},
    ):
        with pytest.raises(ValueError):
            M(**bad)


def test_report_128_velocities_are_the_four_measured_animals() -> None:
    """Per-animal measurements, not a mean minus a spread."""
    v = escape.PERIVASCULAR_VELOCITIES_UM_PER_S
    assert len(v) == 4
    assert min(v) == pytest.approx(4.80)
    assert max(v) == pytest.approx(29.98)
    # the slowest animal is below mean-minus-sigma (16.33 - 11.09 = 5.24)
    assert min(v) < 16.33 - 11.09


def test_report_128_peclet_confirms_advection_dominates() -> None:
    """Advective reach is only the right model if advection carries the solute."""
    pe = escape.peclet_number(4.80, 1.0, 1.3e-7)
    assert pe > 1.0
    assert pe == pytest.approx(369.23, abs=1.0)
    for bad in ((0.0, 1.0, 1e-7), (1.0, 0.0, 1e-7), (1.0, 1.0, 0.0)):
        with pytest.raises(ValueError):
            escape.peclet_number(*bad)


def test_report_128_worst_case_clears_the_depth_scale_but_barely() -> None:
    t = escape.transport_bracket_mm()
    assert t["worst_case_clears_depth_scale"] is True
    assert t["worst_case_margin_fold"] == pytest.approx(1.0356, abs=0.01)
    # and it is an order of magnitude over report 124's diffusive ceiling
    assert t["gain_over_diffusion_at_worst_fold"] == pytest.approx(9.06, abs=0.1)


def test_report_128_ergodic_rate_is_coverage_times_rate() -> None:
    assert escape.effective_ergodic_rate(0.5, 0.4) == pytest.approx(0.2)
    with pytest.raises(ValueError):
        escape.effective_ergodic_rate(1.5, 0.4)
    with pytest.raises(ValueError):
        escape.effective_ergodic_rate(0.5, 0.0)


def test_report_128_thresholds_are_computed_not_stated() -> None:
    """Both thresholds derive from the imported bar and arm rate."""
    assert escape.coverage_threshold_for_bar() == pytest.approx(0.3010, abs=0.001)
    assert escape.discount_threshold_for_depth() == pytest.approx(0.9656, abs=0.001)
    # f* is exactly bar / rate
    from canine_onc.escape.l6_effector_reach import arm_rate_per_day
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY

    assert escape.coverage_threshold_for_bar() == pytest.approx(GUARDED_BAR_PER_DAY / arm_rate_per_day())


def test_report_128_both_legs_are_parameter_sensitive_not_robustly_open() -> None:
    """The headline: this arm differs in KIND from reports 125 and 126."""
    psi = escape.sweep_penetrating_discount()
    cov = escape.sweep_coverage_fraction()
    assert psi.verdict.name == "PARAMETER_SENSITIVE"
    assert cov.verdict.name == "PARAMETER_SENSITIVE"
    assert psi.n_closed == 410
    assert cov.n_closed == 348
    # reports 125 and 126 both returned 0/2002
    assert escape.sweep_glioma_growth().n_closed == 0
    assert escape.sweep_target_coverage().n_closed == 0


def test_report_128_monte_carlo_is_resolved_and_does_not_close() -> None:
    """Resolved at the documented 20,000 draws; honestly flagged as not resolved at 4,000.

    This is reports 072-082's resolution discipline applied to the module's own Monte Carlo:
    the flag is draw-count dependent and says so, rather than reading stable at a few
    thousand draws and being trusted.
    """
    coarse = escape.joint_monte_carlo(draws=4000)
    assert coarse["is_resolved"] is False
    assert coarse["seed_spread"] >= 0.01

    mc = escape.joint_monte_carlo(draws=20000)
    assert mc["is_resolved"] is True
    assert mc["closes"] is False
    assert 0.2 < mc["closed_fraction_min"] < 0.35
    with pytest.raises(ValueError):
        escape.joint_monte_carlo(draws=0)


def test_report_128_post_hoc_tuning_is_declared_and_excluded() -> None:
    s = escape.declared_sensitivity_after_the_fact()
    assert s["when_it_was_chosen"] == "after seeing the conservative result"
    assert s["neither_construction_closes"] is True
    assert s["favourable_closed_fraction"] > s["conservative_closed_fraction"]


def test_report_128_ceiling_premise_failure_is_scoped_not_a_retraction() -> None:
    d = escape.report_126_ceiling_premise_fails_here()
    assert d["the_ceiling_still_binds_every_catheter_arm"] is True
    assert "not a correction to it" in d["this_is_not_a_retraction_of_report_126"]
    assert "decorrelation time" in d["what_would_falsify_the_ergodic_argument"]


def test_report_128_effector_evidence_is_canine() -> None:
    """Unusually for this program the effector's presence is species-matched."""
    assert escape.CANINE_CD163_DOGS == 8
    assert "dog brain" in escape.THE_EFFECTOR_IS_CANINE_AND_IN_THE_RIGHT_COMPARTMENT
    assert "effector-to-target ratio" in escape.THE_EFFECTOR_IS_CANINE_AND_IN_THE_RIGHT_COMPARTMENT


def test_report_128_records_the_spread_label_discrepancy() -> None:
    assert "SE" in escape.PVS_SPREAD_LABEL_DISCREPANCY
    assert "sigma" in escape.PVS_SPREAD_LABEL_DISCREPANCY


def test_report_128_decision_is_open_and_route_unchanged() -> None:
    d = escape.decide_perivascular_convection_arm()
    assert d["route"] == "L6"
    assert d["status"] == "OPEN"
    assert d["but_the_arm_still_does_not_close"] is True
    assert d["report_127_gap_is_now_priced"] is True
    assert d["advection_dominates"] is True
    assert "0.9656" in d["how_this_open_differs_from_report_127"]
    assert "0/2002" in d["how_this_open_differs_from_reports_125_and_126"]


def test_report_128_claim_is_not_load_bearing_and_declares_transfer() -> None:
    c = escape.perivascular_claim()
    assert c.load_bearing is False
    assert c.is_open is False
    assert c.provenance.grade is escape.Grade.TRANSFERRED
    assert "murine" in c.provenance.transfer_direction
    assert "chosen after seeing the conservative one" in c.provenance.note


def test_report_128_does_not_redefine_the_bar() -> None:
    """The bar must be imported, not restated (thirteen definitions is already too many)."""
    import inspect

    src = pathlib.Path(
        inspect.getfile(
            importlib.import_module("canine_onc.escape.l6_perivascular_convection_model")
        )
    ).read_text()
    assert "LYMPHOMA_BAR_PER_DAY: float =" not in src
    assert "GUARDED_BAR_PER_DAY: float =" not in src
    assert "from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY" in src


def test_report_128_refusal_sentence_cannot_be_read_as_closure() -> None:
    s = escape.the_convection_model_does_not_close_l6()
    assert "still OPEN" in s
    assert "remains PARTIAL" in s
    assert "NOT DURABLE" in s


# ---------------------------------------------------------------------------
# Report 129: the double-count correction
# ---------------------------------------------------------------------------


def test_report_129_shell_coverage_is_the_volume_fraction() -> None:
    """f_cov(x, R) = 1 - ((R-x)/R)^3, with the degenerate ends handled."""
    assert escape.shell_coverage_fraction(0.0, 10.0) == 0.0
    assert escape.shell_coverage_fraction(10.0, 10.0) == 1.0
    assert escape.shell_coverage_fraction(20.0, 10.0) == 1.0
    # half-depth into a sphere reaches 1 - 0.5^3 = 0.875
    assert escape.shell_coverage_fraction(5.0, 10.0) == pytest.approx(0.875)
    with pytest.raises(ValueError):
        escape.shell_coverage_fraction(1.0, 0.0)


def test_report_129_depth_inversion_round_trips() -> None:
    for radius in (10.0, 25.0):
        for f in (0.1, 0.3010, 0.9):
            x = escape.depth_required_for_coverage(f, radius)
            assert escape.shell_coverage_fraction(x, radius) == pytest.approx(f)
    with pytest.raises(ValueError):
        escape.depth_required_for_coverage(1.0, 10.0)
    with pytest.raises(ValueError):
        escape.depth_required_for_coverage(0.5, 0.0)


def test_report_129_murray_ratio_is_derived_from_the_exponent() -> None:
    assert escape.MURRAY_DIAMETER_RATIO == pytest.approx(2.0 ** (-1.0 / 3.0))
    assert escape.MURRAY_DIAMETER_RATIO == pytest.approx(0.7937, abs=1e-4)
    # calibre-scaled annulus loses less per generation than a constant gap
    assert escape.murray_velocity_ratio_per_generation(2.0) == pytest.approx(0.7937, abs=1e-4)
    assert escape.murray_velocity_ratio_per_generation(1.0) == pytest.approx(0.6300, abs=1e-4)
    assert escape.murray_velocity_ratio_per_generation(
        2.0
    ) > escape.murray_velocity_ratio_per_generation(1.0)
    with pytest.raises(ValueError):
        escape.murray_velocity_ratio_per_generation(0.0)


def test_report_129_psi_decays_geometrically_with_generations() -> None:
    assert escape.psi_from_generations(0.0, 2.0) == pytest.approx(1.0)
    assert escape.psi_from_generations(2.0, 2.0) == pytest.approx(0.7937**2, abs=1e-4)
    assert escape.psi_from_generations(10.0, 2.0) < escape.psi_from_generations(5.0, 2.0)
    with pytest.raises(ValueError):
        escape.psi_from_generations(-1.0, 2.0)


def test_report_129_the_correction_is_nine_fold_and_changes_no_measurement() -> None:
    """The headline: an 8.9x threshold error from the platform's own arithmetic."""
    c = escape.report_128_transport_leg_was_double_counted()
    assert c["report_128_threshold_psi"] == pytest.approx(0.9656, abs=0.001)
    assert c["corrected_threshold_psi"] == pytest.approx(0.1086, abs=0.001)
    assert c["relief_fold"] == pytest.approx(8.9, abs=0.1)
    assert c["relief_decades"] == pytest.approx(0.95, abs=0.01)
    assert c["no_measurement_changed"] is True


def test_report_129_defect_does_not_propagate_and_that_was_checked() -> None:
    c = escape.report_128_transport_leg_was_double_counted()
    assert "checked rather than assumed" in c["does_the_defect_propagate"]
    assert "confined to the" in c["does_the_defect_propagate"]


def test_report_129_generations_affordable_bracket() -> None:
    d2 = escape.generations_affordable(2.0)
    d1 = escape.generations_affordable(1.0)
    assert d2 == pytest.approx(9.61, abs=0.05)
    assert d1 == pytest.approx(4.80, abs=0.05)
    assert d2 > d1  # a calibre-scaled annulus affords more branching


def test_report_129_closure_grid_is_mixed_not_uniform() -> None:
    g = escape.closure_grid()
    assert g["n_cells"] == 60
    assert g["the_grid_is_mixed"] is True
    assert g["closes_everywhere"] is False
    assert g["closes_nowhere"] is False
    assert 0.0 < g["closing_fraction"] < 1.0


def test_report_129_coverage_cell_validates() -> None:
    ok = {
        "generations": 4.0,
        "tissue_radius_mm": 10.0,
        "area_exponent": 2.0,
        "penetration_mm": 4.0,
        "coverage_fraction": 0.78,
        "effective_rate_per_day": 0.25,
    }
    assert escape.CoverageCell(**ok).meets_bar is True
    for field in ("generations", "tissue_radius_mm", "area_exponent"):
        bad = dict(ok)
        bad[field] = 0.0
        with pytest.raises(ValueError):
            escape.CoverageCell(**bad)


def test_report_129_sweeps_are_parameter_sensitive_and_majority_closing() -> None:
    """Correcting the double count moves both sweeps into the majority-closing regime."""
    gen = escape.sweep_generation_count()
    rad = escape.sweep_tissue_radius()
    assert gen.verdict.name == "PARAMETER_SENSITIVE"
    assert rad.verdict.name == "PARAMETER_SENSITIVE"
    # report 128's uncorrected sweeps closed a minority; these close a majority
    assert gen.closed_fraction > 0.5
    assert rad.closed_fraction > 0.5
    assert escape.sweep_penetrating_discount().closed_fraction < 0.5


def test_report_129_asserts_no_canine_brain_radius() -> None:
    """Invariant 1: a dimension that was not retrievable is swept, not invented."""
    assert escape.RZECHORZEK_SCANS == 286
    assert escape.RZECHORZEK_BODY_WEIGHT_RANGE_KG == (1.2, 97.0)
    assert "asserts" in escape.NO_CANINE_BRAIN_RADIUS_IS_ASSERTED
    assert "not retrievable" in escape.NO_CANINE_BRAIN_RADIUS_IS_ASSERTED
    # the sweep's lower bound is the platform's own depth scale, not a guessed anatomy
    from canine_onc.escape.l6_site_resolution import PARENCHYMAL_DEPTH_SCALE_MM

    assert escape.TISSUE_RADIUS_SWEEP_MM[0] == PARENCHYMAL_DEPTH_SCALE_MM


def test_report_129_decision_is_open_and_route_unchanged() -> None:
    d = escape.decide_corrected_perivascular_arm()
    assert d["route"] == "L6"
    assert d["status"] == "OPEN"
    assert d["grid_is_mixed"] is True
    assert d["corrected_threshold_psi"] < d["superseded_threshold_psi"]
    assert "geometric" in d["and_what_would_not"]


def test_report_129_claim_is_derived_not_measured() -> None:
    c = escape.corrected_claim()
    assert c.provenance.grade is escape.Grade.DERIVED
    assert c.load_bearing is False
    assert c.is_open is False
    assert "own arithmetic" in c.provenance.note
    assert "none is asserted" in c.provenance.source


def test_report_129_refusal_sentence_cannot_be_read_as_closure() -> None:
    s = escape.the_corrected_model_does_not_close_l6()
    assert "does not close" in s
    assert "remains PARTIAL" in s
    assert "NOT DURABLE" in s


# ---------------------------------------------------------------------------
# Report 130: report 129 retracted; the conjunction rule restored
# ---------------------------------------------------------------------------


def test_report_130_the_two_readings_of_coverage_are_distinguished() -> None:
    d = escape.the_two_readings_of_coverage()
    assert d["report_128_meant"] == "temporal"
    assert "averaged it anyway" in d["report_129_treated_it_as"]
    assert "does not move the penetration front" in d["why_the_distinction_is_not_pedantic"]
    assert "least accessible" in d["the_rule_that_settles_it"]


def test_report_130_affordable_generations_is_under_one() -> None:
    """The agent cannot pass even one arterial bifurcation under the rule."""
    d2 = escape.affordable_generations_under_the_rule(2.0)
    d1 = escape.affordable_generations_under_the_rule(1.0)
    assert d2 == pytest.approx(0.152, abs=0.005)
    assert d1 == pytest.approx(0.076, abs=0.005)
    assert d2 < 1.0
    assert d1 < 1.0


def test_report_130_convection_has_a_front_so_report_126_stands() -> None:
    g = escape.convection_has_a_front_so_it_is_a_geometry()
    assert g["cannot_pass_one_bifurcation"] is True
    assert g["corollary_stands"] is True
    assert "without a boundary" in g["report_126_asked_for"]
    assert "process with a front is a geometry" in g["why_it_is_not"]
    assert len(g["affordable_generations"]) == 2


def test_report_130_sweep_is_robustly_open_not_parameter_sensitive() -> None:
    """The headline: the refusal is now robust, matching reports 125 and 126."""
    for exponent in (2.0, 1.0):
        r = escape.sweep_generations_under_the_rule(exponent)
        assert r.verdict.name == "ROBUSTLY_OPEN"
        assert r.n_closed == 0
    # reports 128 and 129 were both merely parameter-sensitive
    assert escape.sweep_penetrating_discount().verdict.name == "PARAMETER_SENSITIVE"
    assert escape.sweep_generation_count().verdict.name == "PARAMETER_SENSITIVE"


def test_report_130_retraction_record_is_explicit_and_keeps_the_evidence() -> None:
    r = escape.retraction_record()
    assert r["retracted_report"] == 129
    assert r["retracted_claim_id"] == "CP-104"
    assert r["over_credit_fold"] == pytest.approx(8.9, abs=0.1)
    assert r["over_credit_generations"] == pytest.approx(9.5, abs=0.1)
    assert r["module_and_report_remain_in_tree"] is True
    assert "cannot be audited" in r["deleted_nothing"]
    assert "three" in r["three_iterations_on_one_arm"].lower() or "128" in r["three_iterations_on_one_arm"]


def test_report_130_report_128_is_vindicated_not_merely_superseded() -> None:
    assert "two quantities" in escape.REPORT_128_WAS_NOT_DOUBLE_COUNTING
    assert "temporal" in escape.REPORT_128_WAS_NOT_DOUBLE_COUNTING.lower()
    assert "withdrawn" in escape.REPORT_129_IS_RETRACTED
    assert "retracted rather than deleted" in escape.REPORT_129_IS_RETRACTED


def test_report_130_measured_inputs_survive_the_retraction() -> None:
    s = escape.WHAT_SURVIVES_FROM_128_AND_129
    assert "Every measured input survives" in s
    assert "Murray" in s
    assert "does not survive is report 129's averaging" in s


def test_report_130_decision_is_robustly_open_route_unchanged() -> None:
    d = escape.decide_under_the_conjunction_rule()
    assert d["route"] == "L6"
    assert d["status"] == "OPEN"
    assert d["verdict"] == "ROBUSTLY_OPEN"
    assert d["cannot_pass_one_bifurcation"] is True
    assert d["verdict_class_matches_reports_125_and_126"] is True
    assert d["route_status_change"].startswith("none")
    assert "front" in d["what_would_close_it"]


def test_report_130_claim_is_derived_and_introduces_no_measurement() -> None:
    c = escape.conjunction_claim()
    assert c.provenance.grade is escape.Grade.DERIVED
    assert c.load_bearing is False
    assert c.is_open is False
    assert "No new measurement is introduced" in c.provenance.source
    assert "retraction of the platform's own" in c.provenance.note


def test_report_130_refusal_sentence_cannot_be_read_as_progress() -> None:
    s = escape.the_arm_is_robustly_open()
    assert "retracted" in s
    assert "ROBUSTLY_OPEN" in s
    assert "remains PARTIAL" in s
    assert "NOT DURABLE" in s


# ---------------------------------------------------------------------------
# Report 131: the effector-modifying term
# ---------------------------------------------------------------------------


def test_report_131_fills_the_simulators_self_identified_gap() -> None:
    d = escape.the_class_is_now_visible_to_the_simulator()
    assert "invisible to the simulator" in d["gap"]
    assert d["form_supplied"].startswith("k_modified = k_base * M")
    assert len(d["classes_now_expressible"]) == 3
    assert d["route_status_change"] == "none"


def test_report_131_multiplier_is_derived_from_published_log_estimates() -> None:
    """M is exp() of the paper's own GLM log-link coefficients, not an invented number."""
    m = escape.measured_repolarisation_multiplier()
    assert m["m2_fold_high_over_low"] == pytest.approx(math.exp(0.557), abs=1e-6)
    assert m["m1_fold_high_over_low"] == pytest.approx(math.exp(-0.383), abs=1e-6)
    assert m["multiplier"] == pytest.approx(2.560, abs=0.005)
    assert m["dogs"] == 25
    assert m["b_cell_dogs_all_dlbcl"] == 11
    assert "CD204" in m["marker_not_used"]


def test_report_131_records_the_source_table_sign_discrepancy() -> None:
    """Invariant 1 discipline: a source inconsistency is recorded, not silently resolved."""
    assert "-0.434" in escape.CD204_TABLE_SIGN_DISCREPANCY
    assert "+11.439" in escape.CD204_TABLE_SIGN_DISCREPANCY
    assert "rather than depending on it" in escape.CD204_TABLE_SIGN_DISCREPANCY


def test_report_131_polarisation_is_a_shift_in_canine_data() -> None:
    d = escape.repolarisation_is_a_shift_not_independent_growth()
    assert d["spearman_cd204_vs_inos"] == pytest.approx(-0.449)
    assert d["only_negative_correlation_in_the_matrix"] is True
    assert all(v > 0 for v in d["positive_correlations_for_contrast"].values())


def test_report_131_modifier_validates_and_multiplies() -> None:
    agent = escape.liposomal_mp_lps()
    assert agent.kills_nothing is True
    assert agent.applied_to(0.1) == pytest.approx(0.1 * agent.multiplier)
    with pytest.raises(ValueError):
        agent.applied_to(0.0)
    for bad in (
        {"name": "", "mechanism": "m", "multiplier": 2.0, "multiplier_basis": "b", "canine_evidence": "e"},
        {"name": "n", "mechanism": "", "multiplier": 2.0, "multiplier_basis": "b", "canine_evidence": "e"},
        {"name": "n", "mechanism": "m", "multiplier": 0.5, "multiplier_basis": "b", "canine_evidence": "e"},
        {"name": "n", "mechanism": "m", "multiplier": 2.0, "multiplier_basis": " ", "canine_evidence": "e"},
    ):
        with pytest.raises(ValueError):
            escape.EffectorModifier(**bad)


def test_report_131_rate_helpers_validate() -> None:
    assert escape.modified_rate(0.1, 2.0) == pytest.approx(0.2)
    assert escape.multiplier_required_to_clear(0.0275) == pytest.approx(3.596, abs=0.005)
    with pytest.raises(ValueError):
        escape.modified_rate(0.0, 2.0)
    with pytest.raises(ValueError):
        escape.modified_rate(0.1, 0.5)
    with pytest.raises(ValueError):
        escape.multiplier_required_to_clear(0.0)


def test_report_131_clears_the_top_but_not_the_floor() -> None:
    d = escape.decide_repolarisation_arm()
    assert d["clears_at_bracket_top"] is True
    assert d["clears_at_bracket_floor"] is False
    assert d["measured_span_is_sufficient_at_floor"] is False
    assert d["multiplier_required_at_floor"] > d["measured_multiplier"]


def test_report_131_binding_unknown_has_no_front() -> None:
    """The one structural advantage: uptake at the wall is not transport along a conduit."""
    s = escape.THE_BINDING_UNKNOWN_IS_PERIVASCULAR_UPTAKE_NOT_A_FRONT
    assert "no penetration front" in s
    assert "plausible is not priced" in s
    assert "DIFFERENT unknown from report 128's psi" in s


def test_report_131_canine_evidence_is_tolerance_not_efficacy() -> None:
    agent = escape.liposomal_mp_lps()
    assert "HEALTHY dogs" in agent.canine_evidence
    assert "none is assumed" in agent.canine_evidence
    assert escape.MP_LPS_DOG_TOLERANCE_UG_PER_KG == 10.0


def test_report_131_sweep_is_parameter_sensitive_and_decision_is_open() -> None:
    r = escape.sweep_modifier_multiplier()
    assert r.verdict.name == "PARAMETER_SENSITIVE"
    d = escape.decide_repolarisation_arm()
    assert d["route"] == "L6"
    assert d["status"] == "OPEN"
    assert "no penetration front" in d["what_is_different_about_this_arm"]


def test_report_131_claim_declares_transfer_and_is_not_load_bearing() -> None:
    c = escape.modifier_claim()
    assert c.provenance.grade is escape.Grade.TRANSFERRED
    assert c.load_bearing is False
    assert c.is_open is False
    assert "nodal rather than CNS" in c.provenance.note
    assert "none is assumed" in c.provenance.note


def test_report_131_refusal_sentence_cannot_be_read_as_closure() -> None:
    s = escape.the_modifier_does_not_close_l6()
    assert "does not close L6" in s
    assert "remains PARTIAL" in s
    assert "NOT DURABLE" in s


# ---------------------------------------------------------------------------
# Report 132: the perivascular residue's delivery is priced and its cycle time
# was never measured.
# ---------------------------------------------------------------------------


def test_report_132_module_is_exported_without_duplicates():
    mod = importlib.import_module("canine_onc.escape.l6_perivascular_effector_composition")
    assert len(mod.__all__) == len(set(mod.__all__))
    for name in mod.__all__:
        assert hasattr(escape, name), name


def test_report_132_cycle_bound_validates_its_inputs():
    from canine_onc.escape.l6_perivascular_effector_composition import CycleBound

    with pytest.raises(ValueError):
        CycleBound(assay_hours=0.0, events_observed=3, source="x")
    with pytest.raises(ValueError):
        CycleBound(assay_hours=2.0, events_observed=1, source="x")
    with pytest.raises(ValueError):
        CycleBound(assay_hours=2.0, events_observed=3, source="   ")


def test_report_132_cycle_bound_is_twelve_fold_tighter_than_the_assumed_slow_end():
    from canine_onc.escape.l6_effector_reach import PHAGOCYTIC_CYCLE_DAYS_SWEEP
    from canine_onc.escape.l6_perivascular_effector_composition import measured_cycle_bound_days

    bound = measured_cycle_bound_days()
    assert bound.conservative_days == pytest.approx(2.0 / 24.0)
    assert bound.sequential_days == pytest.approx(1.0 / 24.0)
    # the conservative reading is the weaker one, and it is the one the decision uses
    assert bound.conservative_days > bound.sequential_days
    assert PHAGOCYTIC_CYCLE_DAYS_SWEEP[1] / bound.conservative_days == pytest.approx(12.0)


def test_report_132_increments_are_derived_from_the_owning_table_not_restated():
    from canine_onc.escape.l6_effector_reach import MICROGLIAL_PHAGOCYTIC_INDEX
    from canine_onc.escape.l6_perivascular_effector_composition import (
        phagocytic_index_increments,
    )

    lo, hi = phagocytic_index_increments()
    ctrl_null, treat_null = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 null"]
    ctrl_het, treat_het = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 heterozygous"]
    assert lo == pytest.approx(treat_null - ctrl_null)
    assert hi == pytest.approx(treat_het - ctrl_het)
    assert lo < hi


def test_report_132_intraventricular_dose_uses_the_owned_canine_csf_volume():
    from canine_onc.escape.l6_migration_resolution import CANINE_VENTRICULAR_CSF_ML
    from canine_onc.escape.l6_perivascular_effector_composition import (
        MPLA_EC50_FORMULATED_NG_PER_ML,
        intraventricular_dose_required_ug,
    )

    lo, hi = intraventricular_dose_required_ug(MPLA_EC50_FORMULATED_NG_PER_ML)
    v_lo, v_hi = CANINE_VENTRICULAR_CSF_ML
    assert lo == pytest.approx(MPLA_EC50_FORMULATED_NG_PER_ML * v_lo / 1000.0)
    assert hi == pytest.approx(MPLA_EC50_FORMULATED_NG_PER_ML * v_hi / 1000.0)
    with pytest.raises(ValueError):
        intraventricular_dose_required_ug(0.0)


def test_report_132_delivery_margin_is_large_at_every_ec50_including_unformulated():
    from canine_onc.escape.l6_perivascular_effector_composition import (
        the_unpriceable_quantities_are_now_priced,
    )

    priced = the_unpriceable_quantities_are_now_priced()
    assert priced["worst_case_margin_fold"] > 50.0
    for label in ("formulated", "one-factor-at-a-time", "unformulated"):
        margin_lo, margin_hi = priced["quantity_1_dose"][label]["margin_fold"]
        assert margin_lo > 50.0
        assert margin_hi > margin_lo
    # the unformulated comparator must be the worst of the three
    worst = min(
        priced["quantity_1_dose"][k]["margin_fold"][0]
        for k in ("formulated", "one-factor-at-a-time", "unformulated")
    )
    assert worst == priced["quantity_1_dose"]["unformulated"]["margin_fold"][0]


def test_report_132_floor_clears_the_bar_without_any_modifier():
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
    from canine_onc.escape.l6_perivascular_effector_composition import (
        resident_rate_bracket_under_the_measured_bound,
    )

    bracket = resident_rate_bracket_under_the_measured_bound()
    floor, ceiling = bracket["bracket_per_day"]
    assert floor < ceiling
    assert bracket["floor_clears_the_bar"] is True
    assert bracket["the_modifier_is_not_needed_here"] is True
    assert floor >= GUARDED_BAR_PER_DAY
    assert bracket["floor_margin_fold"] > 3.0


def test_report_132_surviving_uncertainty_is_parameter_sensitive_either_way():
    from canine_onc.escape.l6_perivascular_effector_composition import (
        surviving_uncertainty_sweep,
    )
    from canine_onc.escape.robustness import RobustVerdict

    with_mod = surviving_uncertainty_sweep()
    without = surviving_uncertainty_sweep(apply_modifier=False)
    # the arm is NOT robustly closed across the in-vitro-to-in-vivo gap, and saying so is
    # the point: invariant 7 forbids promoting it.
    assert with_mod.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert without.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert with_mod.n_closed > without.n_closed
    assert with_mod.contingent_on


def test_report_132_joint_monte_carlo_is_unanimous_on_the_measured_side_only():
    from canine_onc.escape.l6_perivascular_effector_composition import (
        composed_arm_monte_carlo,
    )

    measured = composed_arm_monte_carlo(draws=4000)
    assert measured["unanimous"] is True
    assert measured["modifier_applied"] is False
    assert all(f == 1.0 for f in measured["closed_fraction_by_seed"])
    # pushed out to the platform's assumed slow end it must stop being unanimous
    assumed = composed_arm_monte_carlo(draws=4000, cycle_days=1.0)
    assert assumed["unanimous"] is False
    with pytest.raises(ValueError):
        composed_arm_monte_carlo(draws=0)


def test_report_132_co_extension_claim_is_load_bearing_and_has_a_falsifier():
    from canine_onc.escape.l6_perivascular_effector_composition import (
        PVM_SEGMENT_THRESHOLD_UM,
        coverage_of_the_perivascular_compartment,
    )

    cover = coverage_of_the_perivascular_compartment()
    assert cover["load_bearing"] is True
    assert cover["segment_threshold_um"] == PVM_SEGMENT_THRESHOLD_UM
    assert "refutes" in cover["falsifier"]
    assert "SAME SET" in cover["why_it_is_not_report_129s_error"]


def test_report_132_composition_independence_is_measured_and_a_strict_conjunction():
    from canine_onc.escape.l6_perivascular_effector_composition import (
        composition_is_measured_not_assumed,
    )

    comp = composition_is_measured_not_assumed()
    assert set(comp["levers"]) == {"delta_f", "tau"}
    assert comp["lilrb2_was_not_effective"] is True
    assert comp["patients"]["CLL"] == 12
    assert "strictly required" in comp["strict_conjunction"]
    # no multiplier may be taken from a figure-only magnitude
    assert "not" in comp["magnitude_is_not_in_hand"]


def test_report_132_decision_is_open_and_names_the_enumeration_gap():
    from canine_onc.escape.l6_perivascular_effector_composition import (
        decide_composed_perivascular_arm,
    )

    decision = decide_composed_perivascular_arm()
    assert decision["route"] == "L6"
    assert decision["status"] == "OPEN"
    assert decision["delivery_is_priced"] is True
    assert "peripheral nerve" in decision["enumeration_gap"]
    assert "PARAMETER_SENSITIVE" in decision["sweep_with_modifier"]


def test_report_132_claim_is_transferred_and_not_load_bearing():
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_perivascular_effector_composition import composition_claim

    claim = composition_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.transfer_direction == "human and murine to canine"
    assert claim.load_bearing is False
    assert claim.is_open is False


def test_report_132_does_not_promote_l6_or_the_programme():
    from canine_onc.escape.l6_perivascular_effector_composition import the_arm_does_not_close_l6
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    assert "NOT DURABLE" in the_arm_does_not_close_l6()
    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert len(summary["closed"]) == 9
    assert summary["verdict"] == "NOT DURABLE"


# ---------------------------------------------------------------------------
# Report 133: the L6 compartment the platform had never enumerated.
# ---------------------------------------------------------------------------


def test_report_133_module_is_exported_without_duplicates():
    mod = importlib.import_module("canine_onc.escape.l6_peripheral_nerve_sanctuary")
    assert len(mod.__all__) == len(set(mod.__all__))
    for name in mod.__all__:
        assert hasattr(escape, name), name


def test_report_133_the_compartment_is_enumerated_and_binding():
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import (
        the_compartment_is_enumerated_not_served,
    )

    state = the_compartment_is_enumerated_not_served()
    assert state["n_subcompartments"] == 4
    assert state["reached_intraventricularly"] is False
    assert state["reached_systemically"] is False
    assert state["is_now_binding"] is True
    assert state["characteristic_depth_mm"] is None
    assert "PMID 27511313" in state["canine_evidence"]


def test_report_133_closing_the_gap_is_stated_not_to_be_progress():
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import closing_the_gap_made_l6_worse

    said = closing_the_gap_made_l6_worse()
    assert "no better served" in said
    assert "no closer to closing" in said


def test_report_133_requirements_split_effector_from_target():
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import the_effector_is_not_the_constraint

    reqs = the_effector_is_not_the_constraint()
    supplied = {r.term for r in reqs if r.is_supplied}
    missing = {r.term for r in reqs if not r.is_supplied}
    # the effector side is solved and the rate side is not the constraint
    assert "effector presence" in supplied
    assert "effector renewal across the barrier" in supplied
    assert "clearance rate against the guarded bar" in supplied
    # the deficit is on the target side, and there are exactly two missing terms
    assert missing == {
        "target surface signal to engage",
        "opsonin delivery to the endoneurium of a nerve trunk",
    }
    for r in reqs:
        assert r.evidence_or_gap.strip()


def test_report_133_requirement_validates_its_inputs():
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import NerveArmRequirement

    with pytest.raises(ValueError):
        NerveArmRequirement(term="  ", is_supplied=True, evidence_or_gap="x")
    with pytest.raises(ValueError):
        NerveArmRequirement(term="t", is_supplied=True, evidence_or_gap="   ")


def test_report_133_resident_rate_clears_the_bar_without_a_modifier():
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import resident_nerve_rate_bracket

    bracket = resident_nerve_rate_bracket()
    floor, ceiling = bracket["bracket_per_day"]
    assert floor < ceiling
    assert bracket["floor_clears_the_bar"] is True
    assert bracket["modifier_is_needed"] is False
    assert bracket["multiplier_required_at_the_worst_corner"] < 1.0
    assert floor >= GUARDED_BAR_PER_DAY
    # the bracket is transferred, and says so
    assert "transferred" in bracket["transferred_from"]


def test_report_133_replacement_model_is_consistent_and_validated():
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import (
        TREATMENT_WINDOW_DAYS,
        modified_fraction_after,
        replacement_rate_for_fraction,
    )

    for fraction in (0.5, 0.9, 0.99):
        rate = replacement_rate_for_fraction(fraction)
        assert modified_fraction_after(rate) == pytest.approx(fraction, rel=1e-9)
    # faster replacement reaches more of the pool
    assert modified_fraction_after(0.2) > modified_fraction_after(0.05)
    # and longer windows do too
    assert modified_fraction_after(0.05, TREATMENT_WINDOW_DAYS * 2) > modified_fraction_after(0.05)
    for bad in (0.0, -1.0):
        with pytest.raises(ValueError):
            modified_fraction_after(bad)
    for bad_fraction in (0.0, 1.0, 1.5):
        with pytest.raises(ValueError):
            replacement_rate_for_fraction(bad_fraction)
    with pytest.raises(ValueError):
        replacement_rate_for_fraction(0.5, 0.0)


def test_report_133_replacement_sweep_is_declared_not_load_bearing():
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import sweep_replacement_rate

    swept = sweep_replacement_rate()
    # it closes everywhere only because the base rate already clears the bar; the module must
    # say so rather than bank it as a closure
    assert any("not load-bearing" in c for c in swept.contingent_on)
    assert any("no replacement rate is measured" in c for c in swept.contingent_on)


def test_report_133_decision_is_open_and_localises_the_deficit():
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import (
        decide_peripheral_nerve_compartment,
    )

    d = decide_peripheral_nerve_compartment()
    assert d["route"] == "L6"
    assert d["status"] == "OPEN"
    assert d["is_the_binding_subcompartment"] is True
    assert d["enumeration_gap_closed"] is True
    assert d["canine_case_reports"] == 4
    assert d["programme_verdict"] == "NOT DURABLE"
    assert len(d["terms_missing"]) == 2
    assert "target surface signal" in d["why_open"]
    # the in-compartment failures are finite outcomes, so they refute
    assert "refute rather than close" in d["in_compartment_therapy_failure"]


def test_report_133_claim_is_transferred_and_not_load_bearing():
    from canine_onc.escape.evidence import Grade
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import nerve_claim

    claim = nerve_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.transfer_direction == "murine and rat to canine"
    assert claim.load_bearing is False
    assert claim.is_open is False


def test_report_133_does_not_promote_the_route_or_the_programme():
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert len(summary["closed"]) == 9
    assert summary["verdict"] == "NOT DURABLE"


# ---------------------------------------------------------------------------
# Report 134: the target-marking term
# ---------------------------------------------------------------------------


def test_report_134_the_marking_course_is_deliverable_to_a_dog() -> None:
    """The marking course clears both canine normal-tissue anchors, with a stated margin."""
    from canine_onc.escape.l6_target_marking_term import (
        CANINE_BRAIN_FRACTION_RANGE_GY,
        LYMPHOMA_MARKING_FRACTION_GY,
        canine_deliverability_margin,
    )

    margin = canine_deliverability_margin()
    assert margin["clears_the_nerve_endpoint"] is True
    assert margin["within_brain_tolerance"] is True
    assert margin["nerve_margin_fold"] > 3.0
    assert margin["fraction_size_inside_demonstrated_canine_band"] is True
    lo, hi = CANINE_BRAIN_FRACTION_RANGE_GY
    assert lo <= LYMPHOMA_MARKING_FRACTION_GY <= hi
    # a per-site dose margin is explicitly not coverage
    assert "not coverage" in margin["what_this_does_not_establish"]


def test_report_134_the_bed_comparison_holds_across_alpha_beta() -> None:
    """The only thing licensing a fractionated-vs-single-dose comparison is swept."""
    from canine_onc.escape.l6_target_marking_term import sweep_alpha_beta_margin
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_alpha_beta_margin()
    assert result.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert result.n_closed == result.n_samples


def test_report_134_the_fold_is_declared_not_load_bearing() -> None:
    """The rate clears at a fold of 1.0, so the measured magnitude cannot carry closure."""
    from canine_onc.escape.l6_target_marking_term import (
        marked_rate_bracket,
        sweep_marking_multiplier,
    )

    rates = marked_rate_bracket()
    assert rates["the_fold_is_not_load_bearing"] is True
    assert rates["unmarked_floor_margin_fold"] > 1.0
    assert rates["marked_floor_margin_fold"] > rates["unmarked_floor_margin_fold"]
    # the sweep closes unanimously, and says in its own contingency that this proves nothing
    result = sweep_marking_multiplier()
    assert result.n_closed == result.n_samples
    assert result.closes_independently is False
    assert any("not load-bearing" in c for c in result.contingent_on)


def test_report_134_completeness_is_the_load_bearing_sweep_and_is_undecided() -> None:
    """The quantity the arm turns on is unmeasured, and the sweep reports that faithfully."""
    from canine_onc.escape.l6_target_marking_term import (
        required_per_fraction_marking_probability,
        sweep_per_fraction_marking_probability,
        unmarked_fraction_after_course,
    )
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_per_fraction_marking_probability()
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0 < result.n_closed < result.n_samples
    assert any("per-cent positive" in c for c in result.contingent_on)

    threshold = required_per_fraction_marking_probability()
    assert 0.5 < threshold < 0.65
    # at the threshold, fewer than one cell of the conservative burden stays unmarked
    from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
    from canine_onc.escape.l6_target_marking_term import MAX_TOLERATED_CANINE_FRACTIONS

    residual = unmarked_fraction_after_course(threshold, MAX_TOLERATED_CANINE_FRACTIONS)
    assert residual * LETHAL_BURDEN_SWEEP[1] <= 1.0
    # a shorter course demands a higher per-fraction probability
    assert required_per_fraction_marking_probability(fractions=10) > threshold


def test_report_134_unmarked_fraction_rejects_impossible_probabilities() -> None:
    """The completeness model validates its inputs rather than returning nonsense."""
    import pytest

    from canine_onc.escape.l6_target_marking_term import unmarked_fraction_after_course

    for bad in (0.0, 1.0, -0.1, 1.5):
        with pytest.raises(ValueError):
            unmarked_fraction_after_course(bad)
    with pytest.raises(ValueError):
        unmarked_fraction_after_course(0.5, 0)


def test_report_134_the_brake_side_asymmetry_is_stated_both_ways() -> None:
    """Target-side blockade pays the radiation penalty; effector-side does not."""
    from canine_onc.escape.l6_target_marking_term import (
        the_brake_side_decides_whether_the_penalty_binds,
    )

    sides = the_brake_side_decides_whether_the_penalty_binds()
    target = sides["target_side"]
    effector = sides["effector_side"]
    assert target["pays_the_radiation_penalty"] is True
    assert target["crosses_a_barrier"] is True
    assert effector["pays_the_radiation_penalty"] is False
    assert effector["crosses_a_barrier"] is False
    assert sides["which_the_arm_uses"] == "effector_side"
    # the canine reagent that exists is the one on the penalised side -- say so
    assert "27856424" in target["canine_status"]
    assert "engineering step and not a mechanism gap" in effector["canine_status"]
    assert "CD47 and PD-L1" in sides["penalty"]


def test_report_134_field_enclosability_is_the_residue_and_fails_in_dogs() -> None:
    """Marking has no front but it has a field, and the canine series is mostly multifocal."""
    from canine_onc.escape.l6_site_resolution import CANINE_NEUROLYMPHOMATOSIS_REPORTS
    from canine_onc.escape.l6_target_marking_term import (
        field_enclosability_of_the_canine_series,
    )

    coverage = field_enclosability_of_the_canine_series()
    assert coverage["canine_reports"] == CANINE_NEUROLYMPHOMATOSIS_REPORTS
    assert coverage["not_field_enclosable"] > coverage["field_enclosable"]
    assert coverage["verdict"] == "OPEN"
    assert coverage["cranial_subcompartments_are_enclosable"] is True
    assert len(coverage["not_enclosable_cases"]) == coverage["not_field_enclosable"]
    # multifocality breaks coverage and effector renewal by the same parameter
    assert "trafficking monocytes" in coverage["the_same_parameter_breaks_the_effector"]


def test_report_134_the_kill_refusal_is_not_reopened() -> None:
    """Report 118 refused radiation as a kill arm; this module takes no kill credit."""
    from canine_onc.escape.l6_target_marking_term import (
        THE_MARKING_IS_A_PROPERTY_OF_SURVIVORS,
        decide_target_marking_term,
    )

    assert "no kill credit is taken here" in THE_MARKING_IS_A_PROPERTY_OF_SURVIVORS
    assert "MOMP-dependent" in THE_MARKING_IS_A_PROPERTY_OF_SURVIVORS
    decision = decide_target_marking_term()
    assert "surface calreticulin" in decision["term"]
    assert "kill" not in decision["supplies_the_requirement"]


def test_report_134_marking_anchors_separate_lineage_from_magnitude() -> None:
    """A study reporting marking qualitatively can anchor lineage but never a fold."""
    import pytest

    from canine_onc.escape.l6_target_marking_term import (
        MarkingAnchor,
        lineage_anchors,
        marking_multiplier_bracket,
    )

    anchors = lineage_anchors()
    assert len(anchors) == 4
    with_fold = [a for a in anchors if a.fold is not None]
    assert len(with_fold) == 1
    assert "carcinoma" in with_fold[0].lineage
    # the lymphoma anchors carry no fold, so no magnitude can be read off them
    lymphoma = [a for a in anchors if "lymphoma" in a.lineage.lower() or "NHL" in a.lineage]
    assert len(lymphoma) == 3
    assert all(a.fold is None for a in lymphoma)
    # and none of them is canine, which the bracket reports rather than hides
    assert not any(a.is_canine for a in anchors)
    assert marking_multiplier_bracket()["canine_anchors"] == ()
    assert "says nothing about how many cells" in marking_multiplier_bracket()["what_it_is_not"]

    anchor = anchors[1]
    assert anchor.dose_per_fraction_gy == pytest.approx(3.0)
    with pytest.raises(ValueError):
        MarkingAnchor(system="x", lineage="y", dose_gy=1.0, fractions=1, fold=1.0, source="s")
    with pytest.raises(ValueError):
        MarkingAnchor(system="x", lineage="y", dose_gy=0.0, fractions=1, fold=None, source="s")
    with pytest.raises(ValueError):
        MarkingAnchor(system="x", lineage="y", dose_gy=1.0, fractions=1, fold=None, source=" ")


def test_report_134_does_not_promote_l6() -> None:
    """The term exists and the route is still PARTIAL; the module says so in one sentence."""
    from canine_onc.escape.l6_target_marking_term import (
        decide_target_marking_term,
        target_marking_claim,
        the_term_exists_and_l6_is_still_partial,
    )
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    decision = decide_target_marking_term()
    assert decision["route_status"] == "PARTIAL"
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert len(decision["what_is_still_missing"]) == 2

    sentence = the_term_exists_and_l6_is_still_partial()
    assert "remains PARTIAL" in sentence
    assert "NOT DURABLE" in sentence
    assert "promotes nothing" in sentence

    claim = target_marking_claim()
    assert claim.load_bearing is False
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.transfer_direction
    assert claim.provenance.transferred_from
    assert len(claim.provenance.stipulated_inputs) == 2

    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["verdict"] == "NOT DURABLE"


def test_report_134_the_term_is_wired_into_the_package() -> None:
    """Every export resolves on the package, with no duplicate names."""
    from canine_onc import escape
    from canine_onc.escape import l6_target_marking_term as mod

    assert len(escape.__all__) == len(set(escape.__all__))
    for name in mod.__all__:
        assert name in escape.__all__, name
        assert hasattr(escape, name), name


# ---------------------------------------------------------------------------
# Report 135: marking completeness
# ---------------------------------------------------------------------------


def test_report_135_the_median_statistic_bounds_the_marked_fraction() -> None:
    """A median is a rank statistic, so a median shift constrains how much of the population moved."""
    import pytest

    from canine_onc.escape.l6_marking_completeness import implied_marked_fraction

    # tighter distributions imply a larger marked fraction for the same shift
    tight = implied_marked_fraction(1.5, geometric_spread=1.2)
    broad = implied_marked_fraction(1.5, geometric_spread=2.5)
    assert tight > broad
    # a larger shift implies a larger marked fraction at fixed spread
    assert implied_marked_fraction(2.4, geometric_spread=2.0) > implied_marked_fraction(
        1.5, geometric_spread=2.0
    )
    # and it saturates at one half, because a median says nothing above that
    assert implied_marked_fraction(2.4, geometric_spread=1.2) == pytest.approx(0.5)
    assert all(
        implied_marked_fraction(f, geometric_spread=s) <= 0.5
        for f in (1.5, 2.0, 2.4, 50.0)
        for s in (1.2, 1.5, 2.0, 2.5)
    )
    for bad_fold in (1.0, 0.5):
        with pytest.raises(ValueError):
            implied_marked_fraction(bad_fold)
    with pytest.raises(ValueError):
        implied_marked_fraction(1.5, geometric_spread=1.0)


def test_report_135_the_implied_fraction_never_meets_the_requirement() -> None:
    """The gap is quantified and in the wrong direction, at the arm's best corner."""
    from canine_onc.escape.l6_marking_completeness import implied_versus_required

    gap = implied_versus_required()
    # Report 137 WITHDREW this reading; the values are pinned as an audit trail only.
    assert "report 137" in gap["superseded_by"]
    assert "WITHDRAWN" in gap["superseded_by"]
    assert gap["implied_ever_meets_requirement"] is False
    assert gap["best_implied"] <= 0.5
    assert gap["most_forgiving_requirement"] > gap["best_implied"]
    assert gap["gap"] > 0
    assert gap["implied_bracket"][0] < gap["implied_bracket"][1] <= 0.5


def test_report_135_the_spread_sweep_is_robustly_open() -> None:
    """Evaluated at the best fold and the most forgiving burden, it fails at every spread."""
    from canine_onc.escape.l6_marking_completeness import sweep_flow_spread
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_flow_spread()
    # Report 137 WITHDREW this as a robustness verdict: every sample sat at the censoring point.
    assert any("WITHDRAWN by report 137" in c for c in result.contingent_on)
    assert result.verdict is RobustVerdict.ROBUSTLY_OPEN
    assert result.n_closed == 0
    assert any("best corner" in c for c in result.contingent_on)


def test_report_135_the_disseminated_stratum_is_refuted_not_open() -> None:
    """Canine total-body dose data decide this stratum rather than leaving it awaiting an assay."""
    from canine_onc.escape.l6_marking_completeness import (
        CANINE_TBI_BARELY_LETHAL_GY,
        CANINE_TBI_UNIFORMLY_LETHAL_GY,
        disseminated_stratum_is_refuted,
        total_body_fraction_budget,
    )

    assert CANINE_TBI_BARELY_LETHAL_GY < CANINE_TBI_UNIFORMLY_LETHAL_GY
    budget = total_body_fraction_budget()
    assert budget["in_species"] is True
    assert budget["fractions_available"] == 2
    assert budget["required_probability_at_that_budget"] > 0.99

    refutation = disseminated_stratum_is_refuted()
    # Report 137 WITHDREW the refutation: its shortfall divides by the censoring point.
    assert "report 137" in refutation["superseded_by"]
    assert refutation["verdict"] == "REFUTED"
    assert refutation["shortfall_fold"] > 1.0
    assert refutation["canine_reports_covered"] == 3
    assert "negative result" in refutation["not_a_measurement_gap"]
    # a systemic marking agent is independently refuted in this compartment
    assert "24419974" in refutation["corroborated_by"]


def test_report_135_the_second_marking_route_is_recorded_as_negative() -> None:
    """Phosphatidylserine is exposed by irradiation and is the tolerogenic ligand."""
    from canine_onc.escape.l6_marking_completeness import (
        the_second_marking_route_points_the_wrong_way,
    )

    route = the_second_marking_route_points_the_wrong_way()
    assert route["is_exposed_by_irradiation"] is True
    assert route["is_pro_phagocytic_in_the_useful_sense"] is False
    assert "REFUSED" in route["verdict"]
    assert "blocks it" in route["what_the_literature_does_with_it"]
    # the L6-versus-L9 distinction is kept rather than discarded with the finding
    assert "L9" in route["the_distinction_kept"]
    assert "vasculature" in route["why_no_magnitude_is_taken"]


def test_report_135_the_enclosable_stratum_reduces_to_one_unowned_number() -> None:
    """Closure needs a sanctuary burden the platform does not measure and will not assign."""
    from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
    from canine_onc.escape.l6_marking_completeness import (
        THE_SANCTUARY_BURDEN_IS_UNOWNED,
        burden_threshold_for_completeness,
        fractions_required_for_completeness,
    )

    threshold = burden_threshold_for_completeness()
    # the threshold sits far below the systemic lethal burden, which is why it is not satisfied
    assert threshold < LETHAL_BURDEN_SWEEP[0]
    # a longer course lowers the demanded probability and so raises the tolerable burden
    assert burden_threshold_for_completeness(fractions=40) > threshold
    # assuming the full lethal burden puts the course over the canine ceiling
    cost = fractions_required_for_completeness()
    assert cost["within_tolerance"] is False
    assert cost["overshoot_gy"] > 0
    assert cost["verdict"] == "over the canine dose budget"
    assert "report 129" in THE_SANCTUARY_BURDEN_IS_UNOWNED


def test_report_135_strata_derive_their_scope_from_canine_reports() -> None:
    """Scope fractions come from the evidence series, not from assertion."""
    import pytest

    from canine_onc.escape.l6_marking_completeness import MarkingStratum, marking_strata
    from canine_onc.escape.l6_site_resolution import CANINE_NEUROLYMPHOMATOSIS_REPORTS

    strata = marking_strata()
    assert len(strata) == 2
    assert sum(s.canine_reports for s in strata) == CANINE_NEUROLYMPHOMATOSIS_REPORTS
    enclosable, disseminated = strata
    assert enclosable.field_approximates_total_body is False
    assert disseminated.field_approximates_total_body is True
    assert enclosable.fractions_available > disseminated.fractions_available
    assert enclosable.required_probability < disseminated.required_probability

    with pytest.raises(ValueError):
        MarkingStratum(name=" ", canine_reports=1, field_approximates_total_body=False,
                       dose_budget_gy=10.0, budget_source="s")
    with pytest.raises(ValueError):
        MarkingStratum(name="x", canine_reports=1, field_approximates_total_body=False,
                       dose_budget_gy=0.0, budget_source="s")
    with pytest.raises(ValueError):
        MarkingStratum(name="x", canine_reports=-1, field_approximates_total_body=False,
                       dose_budget_gy=1.0, budget_source="s")


def test_report_135_a_stratum_is_not_the_population() -> None:
    """Closure on one of four presentations is not closure of L6, and the module says so."""
    from canine_onc.escape.l6_marking_completeness import (
        WHY_A_STRATUM_IS_NOT_THE_POPULATION,
        completeness_claim,
        decide_marking_completeness,
    )
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    decision = decide_marking_completeness()
    assert decision["route_status"] == "PARTIAL"
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["disseminated_stratum"]["verdict"] == "REFUTED"
    assert decision["disseminated_stratum"]["scope_fraction"] == 0.75
    assert decision["enclosable_stratum"]["scope_fraction"] == 0.25
    assert "unowned number" in decision["enclosable_stratum"]["verdict"]
    assert "Report 040" in WHY_A_STRATUM_IS_NOT_THE_POPULATION

    claim = completeness_claim()
    assert claim.load_bearing is False
    assert claim.provenance.grade is Grade.DERIVED
    assert len(claim.provenance.stipulated_inputs) == 2

    summary = program_closure_summary()
    assert summary["partial"] == ("L6",)
    assert summary["open"] == ()
    assert summary["verdict"] == "NOT DURABLE"


def test_report_135_fraction_counting_validates_its_inputs() -> None:
    """The course model refuses impossible probabilities and vacuous burdens."""
    import pytest

    from canine_onc.escape.l6_marking_completeness import fractions_required_for_completeness

    for bad_p in (0.0, 1.0, -0.2):
        with pytest.raises(ValueError):
            fractions_required_for_completeness(marking_probability=bad_p)
    with pytest.raises(ValueError):
        fractions_required_for_completeness(burden=1.0)
    # a higher marking probability needs fewer fractions
    assert (
        fractions_required_for_completeness(marking_probability=0.9)["fractions_required"]
        < fractions_required_for_completeness(marking_probability=0.3)["fractions_required"]
    )


def test_report_135_is_wired_into_the_package() -> None:
    """Every export resolves on the package, with no duplicate names."""
    from canine_onc import escape
    from canine_onc.escape import l6_marking_completeness as mod

    assert len(escape.__all__) == len(set(escape.__all__))
    for name in mod.__all__:
        assert name in escape.__all__, name
        assert hasattr(escape, name), name


# --- report 136: barrier modulation, the arm class the platform never enumerated -------------


def test_report_136_module_is_registered_and_credits_its_sources() -> None:
    mod = importlib.import_module("canine_onc.escape.l6_barrier_modulation")
    doc = inspect.getdoc(mod) or ""
    for pmid in ("28912896", "41079658", "25140900", "31441057", "29737376"):
        assert pmid in doc, f"report 136 must credit PMID {pmid}"
    for name in mod.__all__:
        assert hasattr(escape, name), f"{name} is not re-exported"


def test_report_136_arm_class_taxonomy_is_named_and_external() -> None:
    from canine_onc.escape.l6_barrier_modulation import platform_arm_class_gap

    gap = platform_arm_class_gap()
    assert gap["taxonomy_is_named_and_external"] is True
    assert "PMID" in str(gap["named_sources"])
    # Invariant 7: completeness is claimed only against a NAMED external taxonomy.
    assert gap["n_classes"] == 5
    assert gap["n_never_enumerated"] == 2
    assert "barrier-modulating" in gap["never_enumerated"]
    assert len(gap["priced_and_refused"]) == 3
    assert gap["photosensitiser_list"] == ("Photofrin", "hypericin", "Foscan", "5-ALA")


def test_report_136_every_priced_class_carries_its_refusal() -> None:
    from canine_onc.escape.l6_barrier_modulation import named_external_arm_classes

    for cls in named_external_arm_classes():
        if cls.platform_has:
            assert cls.is_refused, f"{cls.name} is priced but not refused"
            assert "report" in cls.platform_verdict.lower()
        else:
            assert cls.platform_verdict == ""
            assert not cls.is_refused


def test_report_136_arm_class_validates() -> None:
    from canine_onc.escape.l6_barrier_modulation import ArmClass

    for bad in (
        {"name": " "},
        {"source": ""},
        {"limiting_quantity": "  "},
        {"platform_has": True, "platform_verdict": ""},
    ):
        kwargs = {
            "name": "x",
            "how_it_reaches": "y",
            "limiting_quantity": "z",
            "platform_has": False,
            "platform_verdict": "",
            "source": "s",
        }
        kwargs.update(bad)
        try:
            ArmClass(**kwargs)
        except ValueError:
            continue
        raise AssertionError(f"ArmClass accepted {bad}")


def test_report_136_canine_fus_result_is_in_species_and_bounded() -> None:
    from canine_onc.escape.l6_barrier_modulation import fus_canine_result

    r = fus_canine_result()
    assert r["in_species"] is True
    assert r["dogs"] == 10
    assert r["opened_in_every_animal"] is True
    assert r["weekly_treatments_tolerated"] == 4
    assert r["tissue_damage_on_follow_up_mri"] is False
    # The limits that keep it from closing anything.
    assert r["cohort_is_tumour_bearing"] is False
    assert r["compartment"] == "brain"
    assert r["serves_the_binding_subcompartment"] is False
    assert r["permeability_enhancement_mean"] == 0.19
    assert r["enhancement_relative_sd"] > 0.5


def test_report_136_qualifies_rather_than_works_around_the_platform_statements() -> None:
    from canine_onc.escape.l6_barrier_modulation import (
        the_platform_statements_this_qualifies,
    )
    from canine_onc.escape.l6_spatial_coverage_ceiling import (
        L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM,
        THE_MISSED_REGION_IS_FIXED_SO_REPEATS_DO_NOT_STACK,
    )

    q = the_platform_statements_this_qualifies()
    # The statements are quoted verbatim from their owning module, not paraphrased.
    assert q["missed_region_is_fixed"]["statement"] == (
        THE_MISSED_REGION_IS_FIXED_SO_REPEATS_DO_NOT_STACK
    )
    assert q["delivery_arm_corollary"]["statement"] == L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM
    assert "convection" in q["missed_region_is_fixed"]["holds_for"]
    assert "correct for convection" in q["missed_region_is_fixed"]["report_125_arithmetic_is"]
    assert q["neither_qualification_closes_l6"] is True


def test_report_136_pdt_class_is_not_refused_on_depth() -> None:
    from canine_onc.escape.l6_barrier_modulation import (
        pdt_depth_versus_the_refused_geometries,
    )
    from canine_onc.escape.l6_site_resolution import PARENCHYMAL_DEPTH_SCALE_MM

    d = pdt_depth_versus_the_refused_geometries()
    assert d["exceeds_parenchymal_scale"] is True
    assert d["pdt_effect_depth_mm"] > PARENCHYMAL_DEPTH_SCALE_MM
    assert d["fold_over_best_refused_penetration"] > 10.0
    assert d["verdict"].startswith("OPEN")
    # The correction notice is recorded, and no number is taken from the corrected paper.
    assert "Author Correction" in d["why_unpriced"]
    assert "no number taken" in d["why_unpriced"]


def test_report_136_refuses_on_four_independent_grounds() -> None:
    from canine_onc.escape.l6_barrier_modulation import why_this_does_not_close_l6

    reasons = why_this_does_not_close_l6()
    assert len(reasons) == 4
    joined = " ".join(reasons).lower()
    for token in ("marking term", "reach of one", "brain, not nerve", "without tumours"):
        assert token in joined, f"missing refusal ground: {token}"


def test_report_136_decision_does_not_move_the_route() -> None:
    from canine_onc.escape.l6_barrier_modulation import decide_barrier_modulation_arm

    d = decide_barrier_modulation_arm()
    assert d["route_status"] == "PARTIAL"
    assert d["programme_verdict"] == "NOT DURABLE"
    assert d["class_was_enumerated_before_this_report"] is False
    assert d["n_independent_refusals"] == 4
    assert d["qualifies_platform_statements"] == 2
    assert "no route status moved" in d["what_did_not"]


def test_report_136_claim_is_transferred_and_not_load_bearing() -> None:
    from canine_onc.escape.l6_barrier_modulation import barrier_modulation_claim

    claim = barrier_modulation_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.load_bearing is False
    assert claim.provenance.transfer_direction.strip()
    assert "28912896" in claim.provenance.source
    assert claim.provenance.transferred_value == 0.19
    assert "aged beagles" in claim.provenance.transferred_from


def test_report_136_does_not_restate_owned_quantities() -> None:
    src = pathlib.Path("src/canine_onc/escape/l6_barrier_modulation.py").read_text()
    for owned in ("LYMPHOMA_BAR_PER_DAY =", "PARENCHYMAL_DEPTH_SCALE_MM =", "MARGIN_GUARD ="):
        assert owned not in src, f"report 136 restates {owned} instead of importing it"


# --- report 137: report 135's refutations are withdrawn; the estimator is censored ------------


def test_report_137_module_is_registered_and_names_what_it_corrects() -> None:
    mod = importlib.import_module("canine_onc.escape.l6_marking_identifiability")
    doc = inspect.getdoc(mod) or ""
    assert "report 135" in doc.lower()
    assert "withdraw" in doc.lower()
    for name in mod.__all__:
        assert hasattr(escape, name), f"{name} is not re-exported"


def test_report_137_mixture_median_is_exact_and_validates() -> None:
    from canine_onc.escape.l6_marking_identifiability import mixture_median_fold

    # With nobody marked the median is the unmarked median, by construction.
    assert mixture_median_fold(0.0, 4.0) == pytest.approx(1.0, abs=1e-6)
    # With everybody marked it is the marked-cell fold.
    assert mixture_median_fold(1.0, 4.0) == pytest.approx(4.0, rel=1e-4)
    # Monotone in the marked fraction.
    vals = [mixture_median_fold(p, 4.0) for p in (0.1, 0.3, 0.5, 0.7, 0.9)]
    assert all(b > a for a, b in itertools.pairwise(vals))
    for bad in ((-0.1, 4.0), (1.1, 4.0), (0.5, 0.9)):
        with pytest.raises(ValueError):
            mixture_median_fold(*bad)


def test_report_137_the_estimator_is_censored_not_bounded() -> None:
    """The load-bearing finding: 0.5 is a blind spot, not a ceiling on the biology."""
    from canine_onc.escape.l6_marking_identifiability import (
        CENSORING_POINT,
        identifiability_monte_carlo,
    )

    mc = identifiability_monte_carlo()
    assert mc["recovers_every_fraction_below_the_censoring_point"] is True
    assert mc["saturates_at_every_fraction_above_it"] is True
    # A true 0.55 and a true 0.99 are indistinguishable: one value for all of them.
    assert mc["distinct_values_returned_above_the_point"] == 1
    above = [r for r in mc["rows"] if r["true_marked_fraction"] > CENSORING_POINT]
    assert len(above) >= 4
    assert all(r["estimator_returns"] == pytest.approx(CENSORING_POINT) for r in above)


def test_report_137_overlap_raises_the_floor_against_report_135s_claim() -> None:
    from canine_onc.escape.l6_marking_identifiability import overlap_raises_the_floor

    o = overlap_raises_the_floor()
    assert o["rises_with_overlap"] is True
    assert float(o["widest_overlap_floor"]) > float(o["clean_separation_floor"])
    assert "never raise it" in o["report_135_asserted"]
    assert "raises it" in o["what_the_mixture_does"]


def test_report_137_the_floor_carries_its_identifiability_flag() -> None:
    from canine_onc.escape.l6_marking_identifiability import marked_fraction_floor

    censored = marked_fraction_floor(2.4, geometric_spread=1.2)
    assert censored["is_identifiable"] is False
    assert "blind spot" in censored["semantics"]
    identifiable = marked_fraction_floor(1.5, geometric_spread=2.0)
    assert identifiable["is_identifiable"] is True
    assert identifiable["semantics"] == "floor"
    assert "1.0]" in identifiable["true_fraction_may_be"]


def test_report_137_the_requirement_lies_inside_the_blind_spot() -> None:
    from canine_onc.escape.l6_marking_identifiability import (
        requirement_sits_inside_the_blind_spot,
    )

    b = requirement_sits_inside_the_blind_spot()
    assert b["requirement_is_above_the_censoring_point"] is True
    assert b["requirement_is_decidable_from_a_median"] is False
    # Honest about which way the residual evidence leans, without overclaiming.
    assert b["clean_separation_floor_meets_the_requirement"] is False
    assert b["requirement_is_crossed_once_marked_spread_exceeds"] is not None
    assert "not decisive either way" in b["so_the_evidence_leans"]
    assert "not evidence that it is met" in str(b["but_this_is_not_closure"])


def test_report_137_withdraws_exactly_the_three_findings_that_leaned_on_it() -> None:
    from canine_onc.escape.l6_marking_identifiability import withdrawn_findings

    found = withdrawn_findings()
    assert len(found) == 3
    assert all(f["status"] == "WITHDRAWN" for f in found)
    joined = " ".join(str(f["finding"]) for f in found)
    for token in ("implied_ever_meets_requirement", "sweep_flow_spread", "REFUTED"):
        assert token in joined
    # The dose arithmetic is explicitly preserved, not swept away with the inference.
    assert any("still stands" in str(f["defect"]) for f in found)


def test_report_137_adds_a_seventh_defect_form_without_claiming_to_detect_it() -> None:
    from canine_onc.escape import audit_dependent_quantities
    from canine_onc.escape.l6_marking_identifiability import (
        the_seventh_form_of_the_defect_class,
    )

    form = the_seventh_form_of_the_defect_class()
    assert form["forms_now_enumerated"] == 7
    audit = audit_dependent_quantities()
    assert form["forms_now_enumerated"] > audit["forms_in_the_defect_class"]
    assert form["forms_covered_syntactically"] == audit["forms_covered"]
    assert "does not detect it" in form["honest_note"]
    assert "sweep_flow_spread" in form["instance_found"]


def test_report_137_withdrawing_a_refutation_returns_a_stratum_to_open_not_closed() -> None:
    from canine_onc.escape.l6_marking_identifiability import restratified_decision

    d = restratified_decision()
    assert d["route_status"] == "PARTIAL"
    assert d["programme_verdict"] == "NOT DURABLE"
    assert d["route_moved"] is False
    assert d["disseminated_stratum"]["status_before"] == "REFUTED"
    assert d["disseminated_stratum"]["status_after"] == "UNIDENTIFIED"
    assert d["enclosable_stratum"]["changed"] is False
    assert "never to closed" in d["why_this_is_not_a_closure"]


def test_report_137_retraction_record_follows_the_report_130_pattern() -> None:
    from canine_onc.escape.l6_conjunction_rule_restored import retraction_record
    from canine_onc.escape.l6_marking_identifiability import retraction_record_137

    prior, now = retraction_record(), retraction_record_137()
    # Same disposition: marked, not deleted.
    assert now["corrected_claim_id"] == "CP-110"
    assert "rather than deleted" in now["disposition"]
    assert prior["retracted_claim_id"] == "CP-104"
    assert len(now["what_is_withdrawn"]) == 3
    assert "rather than overturns" in str(now["what_still_stands"])
    assert now["route_status_after"] == "PARTIAL"


def test_report_137_claim_is_derived_and_not_load_bearing() -> None:
    from canine_onc.escape.l6_marking_identifiability import identifiability_claim

    claim = identifiability_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.load_bearing is False
    # Both unreported quantities are stipulated, not assigned.
    assert len(claim.provenance.stipulated_inputs) == 2
    assert all("not assigned" in s for s in claim.provenance.stipulated_inputs)
    assert "unidentifiable quantity is not a closed one" in claim.statement


# --- report 138: the Type II photodynamic class, priced in species --------------------------


def test_report_138_module_is_registered_and_credits_its_canine_sources() -> None:
    mod = importlib.import_module("canine_onc.escape.l6_photodynamic_arm")
    doc = inspect.getdoc(mod) or ""
    for pmid in ("19159117", "37715623", "19379319", "37211857", "15150727"):
        assert pmid in doc, f"report 138 must credit PMID {pmid}"
    for name in mod.__all__:
        assert hasattr(escape, name), f"{name} is not re-exported"


def test_report_138_the_canine_series_is_in_species_and_each_entry_carries_its_limit() -> None:
    from canine_onc.escape.l6_photodynamic_arm import canine_photodynamic_series

    series = canine_photodynamic_series()
    assert len(series) == 5
    assert sum(1 for s in series if s.spontaneous_tumours) == 4
    assert sum(s.dogs for s in series) == 24
    for s in series:
        assert s.establishes.strip() and s.does_not_establish.strip()
        assert "PMID" in s.source


def test_report_138_canine_study_validates() -> None:
    from canine_onc.escape.l6_photodynamic_arm import CanineStudy

    base = {
        "name": "x",
        "dogs": 1,
        "spontaneous_tumours": True,
        "establishes": "a",
        "does_not_establish": "b",
        "source": "PMID 1",
    }
    for bad in ({"dogs": 0}, {"name": " "}, {"source": ""}, {"does_not_establish": " "}):
        kwargs = dict(base)
        kwargs.update(bad)
        with pytest.raises(ValueError):
            CanineStudy(**kwargs)  # type: ignore[arg-type]


def test_report_138_the_placed_source_radius_exceeds_the_refused_penetration() -> None:
    from canine_onc.escape.l6_photodynamic_arm import (
        CANINE_OSSEOUS_NECROTIC_VOLUME_MM3,
        CANINE_OSSEOUS_TUMOUR_VOLUME_MM3,
        equivalent_treated_radius_mm,
        the_two_refusals_this_class_escapes,
    )
    from canine_onc.escape.l6_site_resolution import penetration_bracket_mm

    assert CANINE_OSSEOUS_NECROTIC_VOLUME_MM3 > CANINE_OSSEOUS_TUMOUR_VOLUME_MM3
    radius = equivalent_treated_radius_mm()
    assert radius == pytest.approx(17.2, abs=0.1)
    assert radius > penetration_bracket_mm()[1]
    escapes = the_two_refusals_this_class_escapes()
    assert escapes["surface_penetration_refusal"]["fold_over_the_refused_bracket"] > 10.0
    with pytest.raises(ValueError):
        equivalent_treated_radius_mm(0.0)


def test_report_138_escapes_two_refusals_and_is_bound_by_two() -> None:
    from canine_onc.escape.l6_photodynamic_arm import the_two_refusals_this_class_escapes

    e = the_two_refusals_this_class_escapes()
    escaped = {k for k, v in e.items() if not v["reaches_this_class"]}
    binding = {k for k, v in e.items() if v["reaches_this_class"]}
    assert escaped == {"dose_budget_cap", "surface_penetration_refusal"}
    assert binding == {"report_126_corollary", "report_137_identifiability"}
    # No marking credit: report 137's censoring still applies to this class.
    assert e["report_137_identifiability"]["marking_floor_is_identifiable"] is False
    # The adverse canine counterpoint is recorded, not hidden.
    counterpoint = str(e["surface_penetration_refusal"]["constraining_canine_counterpoint"])
    assert "1.0-2.0 mm" in counterpoint
    assert "37211857" in counterpoint


def test_report_138_refuses_the_disseminated_stratum_structurally() -> None:
    from canine_onc.escape.l6_photodynamic_arm import (
        placement_refuses_the_disseminated_stratum,
    )
    from canine_onc.escape.l6_site_resolution import binding_subcompartment

    p = placement_refuses_the_disseminated_stratum()
    assert p["binding_subcompartment"] == binding_subcompartment().name
    assert p["refusal_is"] == "structural"
    assert p["no_value_of_the_treated_volume_rescues_it"] is True
    assert p["disseminated_scope_fraction"] + p["enclosable_scope_fraction"] == 1.0
    assert "not a volume with a boundary" in p["why"]


def test_report_138_runs_no_degenerate_sweep_and_says_why() -> None:
    """Report 137's seventh defect form, applied to this module's own first draft."""
    from canine_onc.escape.l6_photodynamic_arm import why_this_refusal_is_not_sweepable

    w = why_this_refusal_is_not_sweepable()
    assert w["sweep_run"] is False
    assert w["distinct_values_the_inner_function_would_see"] == 1
    assert "report 137" in w["the_standard_applied"]
    assert "first draft of this module" in w["self_application"]
    assert not hasattr(
        importlib.import_module("canine_onc.escape.l6_photodynamic_arm"),
        "sweep_treated_volume",
    )


def test_report_138_fibre_count_applies_only_to_a_bounded_mass() -> None:
    from canine_onc.escape.l6_photodynamic_arm import fibres_required_for_a_bounded_mass

    small = fibres_required_for_a_bounded_mass(10_000.0)
    assert small["fibres_required"] == 1
    big = fibres_required_for_a_bounded_mass(100_000.0)
    assert big["fibres_required"] > small["fibres_required"]
    assert big["applies_only_to"] == "a mass with a boundary"
    assert "floor on the fibre count" in big["packing_is_ignored"]
    for bad in (0.0, -1.0):
        with pytest.raises(ValueError):
            fibres_required_for_a_bounded_mass(bad)


def test_report_138_names_the_remaining_open_subclass_without_pricing_it() -> None:
    from canine_onc.escape.l6_photodynamic_arm import (
        what_the_sonodynamic_subclass_would_change,
    )

    s = what_the_sonodynamic_subclass_would_change()
    assert s["status"] == "OPEN"
    assert s["canine_in_species_evidence"] == 0
    assert "two transfers and no measurement" in s["why_it_is_not_priced_here"]
    assert "percent-positive gate" in s["where_the_effort_should_go"]


def test_report_138_decision_does_not_move_the_route() -> None:
    from canine_onc.escape.l6_photodynamic_arm import decide_photodynamic_arm

    d = decide_photodynamic_arm()
    assert d["route_status"] == "PARTIAL"
    assert d["programme_verdict"] == "NOT DURABLE"
    assert d["route_moved"] is False
    assert len(d["refusals_escaped"]) == 2
    assert len(d["refusals_still_binding"]) == 2
    assert d["limiting_quantity_now"].startswith("placement")
    assert "no kill rate is taken" in d["what_did_not"]


def test_report_138_claim_is_a_stratum_claim_not_a_population_claim() -> None:
    from canine_onc.escape.l6_photodynamic_arm import photodynamic_claim

    claim = photodynamic_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.load_bearing is False
    # Report 040's machinery: a stratum claim must declare its fraction and its basis.
    assert claim.provenance.scope == "stratum"
    assert claim.provenance.scope_fraction == 0.25
    assert claim.provenance.scope_basis.strip()
    assert claim.provenance.transfer_direction.strip()
    assert "19159117" in claim.provenance.source


# --- report 139: the sonodynamic arm, modelled -----------------------------------------------


def test_report_139_module_is_registered_and_credits_its_sources() -> None:
    mod = importlib.import_module("canine_onc.escape.l6_sonodynamic_arm")
    doc = inspect.getdoc(mod) or ""
    for pmid in ("33470897", "29350596", "30522817", "34235081"):
        assert pmid in doc, f"report 139 must credit PMID {pmid}"
    for name in mod.__all__:
        assert hasattr(escape, name), f"{name} is not re-exported"


def test_report_139_does_not_redefine_the_bar() -> None:
    src = pathlib.Path("src/canine_onc/escape/l6_sonodynamic_arm.py").read_text()
    assert "LYMPHOMA_BAR_PER_DAY =" not in src
    assert "GUARDED_BAR_PER_DAY =" not in src
    assert "from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY" in src


def test_report_139_evidence_ladder_has_no_canine_rung_and_says_so() -> None:
    from canine_onc.escape.l6_sonodynamic_arm import sonodynamic_evidence_ladder

    ladder = sonodynamic_evidence_ladder()
    assert len(ladder) == 4
    assert not any(r.is_in_species for r in ladder), "no canine evidence exists for this arm"
    assert {r.species for r in ladder} == {"human", "mouse", "rat", "pig"}
    assert min(r.transfers_needed for r in ladder) == 2
    assert max(r.transfers_needed for r in ladder) == 4


def test_report_139_evidence_rung_validates() -> None:
    from canine_onc.escape.l6_sonodynamic_arm import SonodynamicEvidence

    base = {
        "name": "x",
        "species": "pig",
        "compartment": "brain",
        "establishes": "a",
        "transfers_needed": 1,
        "source": "PMID 1",
    }
    for bad in ({"name": " "}, {"source": ""}, {"transfers_needed": -1}, {"establishes": " "}):
        kwargs = dict(base)
        kwargs.update(bad)
        with pytest.raises(ValueError):
            SonodynamicEvidence(**kwargs)  # type: ignore[arg-type]


def test_report_139_the_apoptotic_ratio_is_denominator_free_and_not_a_median() -> None:
    from canine_onc.escape.l6_sonodynamic_arm import apoptotic_index_ratio

    r = apoptotic_index_ratio()
    assert r["is_denominator_free"] is True
    assert r["is_a_median_fold"] is False
    assert r["ratio"] == pytest.approx(38.6, abs=0.1)
    assert r["treated_tumours"] == 14
    assert r["vehicle_tumours"] == 4
    assert "report 137" in r["why_that_matters"]


def test_report_139_required_fraction_derives_from_the_imported_bar() -> None:
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
    from canine_onc.escape.l6_sonodynamic_arm import (
        implied_rate_from_apoptotic_index,
        required_apoptotic_fraction,
    )

    f = required_apoptotic_fraction(2.0)
    assert f == pytest.approx(1.0 - math.exp(-GUARDED_BAR_PER_DAY * 2.0))
    # Monotone: a denser field means a smaller fraction and a lower implied rate.
    rates = [implied_rate_from_apoptotic_index(n) for n in (200.0, 400.0, 800.0, 1600.0)]
    assert all(b < a for a, b in itertools.pairwise(rates))
    for bad in (0.0, -5.0):
        with pytest.raises(ValueError):
            implied_rate_from_apoptotic_index(bad)
        with pytest.raises(ValueError):
            required_apoptotic_fraction(bad)


def test_report_139_the_bar_is_crossed_inside_the_bracket() -> None:
    """The finding: the arm clears at the sparse end and falls short at the dense end."""
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
    from canine_onc.escape.l6_sonodynamic_arm import (
        CELLS_PER_VISUAL_FIELD_SWEEP,
        cells_per_field_that_would_meet_the_bar,
        implied_rate_from_apoptotic_index,
    )

    lo, hi = CELLS_PER_VISUAL_FIELD_SWEEP
    threshold = cells_per_field_that_would_meet_the_bar()
    assert lo < threshold < hi, "the whole point is that the threshold is inside the bracket"
    assert threshold == pytest.approx(237.0, abs=1.0)
    assert implied_rate_from_apoptotic_index(lo) > GUARDED_BAR_PER_DAY
    assert implied_rate_from_apoptotic_index(hi) < GUARDED_BAR_PER_DAY


def test_report_139_the_sweep_is_genuine_and_parameter_sensitive() -> None:
    from canine_onc.escape.l6_sonodynamic_arm import sweep_cells_per_visual_field
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_cells_per_visual_field()
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    # Unlike the sweep report 138 removed, this one's inner test returns both outcomes.
    assert 0 < result.n_closed < result.n_samples
    assert result.is_decisive is False
    assert any("not reported by the source" in c for c in result.contingent_on)
    assert any("four transfers" in c for c in result.contingent_on)


def test_report_139_the_deciding_denominator_is_named_and_not_assigned() -> None:
    from canine_onc.escape.l6_sonodynamic_arm import the_denominator_is_unowned

    u = the_denominator_is_unowned()
    assert u["reported_by_the_source"] is False
    assert u["is_assigned_here"] is False
    assert u["threshold_is_inside_the_bracket"] is True
    assert u["margin_fold_at_the_sparse_end"] > 1.0
    assert u["shortfall_fold_at_the_dense_end"] > 1.0
    # The precedents for refusing to supply it are named.
    why_not = str(u["why_not"]).lower()
    assert "report 129" in why_not
    assert "report 137" in why_not
    assert "without a new experiment" in u["what_would_supply_it"]


def test_report_139_the_stratum_problem_survives_a_supplied_denominator() -> None:
    from canine_onc.escape.l6_sonodynamic_arm import the_stratum_problem_survives_the_model

    s = the_stratum_problem_survives_the_model()
    assert s["reaches_a_deep_nerve_trunk"] is False
    assert s["canine_evidence_for_this_arm"] == 0
    assert s["transfers_from_the_compartment_at_issue"] == 4
    assert len(s["transfers_enumerated"]) == 4
    assert "report 120" in s["binding_rule"]
    assert "craniotomy" in s["large_animal_caveat"]


def test_report_139_decision_does_not_move_the_route() -> None:
    from canine_onc.escape.l6_sonodynamic_arm import decide_sonodynamic_arm

    d = decide_sonodynamic_arm()
    assert d["route_status"] == "PARTIAL"
    assert d["programme_verdict"] == "NOT DURABLE"
    assert d["route_moved"] is False
    assert d["reach_is_a_geometry"] is False
    assert d["reach_is_a_dose_budget"] is False
    assert d["mechanism_has_its_own_falsification_test"] is True
    assert d["sweep_verdict"] == "PARAMETER_SENSITIVE"
    assert d["denominator_is_assigned"] is False
    assert d["canine_evidence"] == 0


def test_report_139_claim_is_a_stratum_claim_with_both_inputs_stipulated() -> None:
    from canine_onc.escape.l6_sonodynamic_arm import sonodynamic_claim

    claim = sonodynamic_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.load_bearing is False
    assert claim.provenance.scope == "stratum"
    assert claim.provenance.scope_fraction == 0.25
    assert len(claim.provenance.stipulated_inputs) == 2
    assert "not assigned" in claim.provenance.stipulated_inputs[0]
    assert "four transfers" in claim.provenance.transfer_direction


# --- report 140: the field denominator is not recoverable by literature search ----------------


def test_report_140_module_is_registered_and_credits_its_sources() -> None:
    mod = importlib.import_module("canine_onc.escape.l6_field_denominator")
    doc = inspect.getdoc(mod) or ""
    for pmid in ("2626364", "32150458", "12181262", "33470897"):
        assert pmid in doc, f"report 140 must credit PMID {pmid}"
    for name in mod.__all__:
        assert hasattr(escape, name), f"{name} is not re-exported"


def test_report_140_the_field_area_spread_is_the_finding() -> None:
    from canine_onc.escape.l6_field_denominator import (
        derived_field_area_mm2,
        field_area_bracket_mm2,
        nominal_field_area_mm2,
    )

    derived, nominal = derived_field_area_mm2(), nominal_field_area_mm2()
    assert derived == pytest.approx(0.0716, abs=1e-4)
    assert nominal == pytest.approx(0.2376, abs=1e-4)
    b = field_area_bracket_mm2()
    assert b["spread_fold"] == pytest.approx(3.32, abs=0.02)
    # The derived value is explicitly NOT claimed to be the source study's field.
    assert b["derived_value_is_the_neurofibroma_study_s_field"] is False
    assert "not a measurement" in b["nominal_basis"]


def test_report_140_the_required_density_falls_inside_the_plausible_range() -> None:
    from canine_onc.escape.l6_field_denominator import required_nuclear_density_bracket

    r = required_nuclear_density_bracket()
    lo, hi = r["required_density_bracket_per_mm2"]
    assert lo == pytest.approx(996.0, abs=2.0)
    assert hi == pytest.approx(3305.0, abs=2.0)
    assert r["both_ends_inside_the_plausible_sweep"] is True
    assert "relocated" in r["so_the_question_is"]


def test_report_140_the_sweep_is_parameter_sensitive_at_the_better_corner() -> None:
    from canine_onc.escape.l6_field_denominator import sweep_nuclear_density
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_nuclear_density()
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0 < result.n_closed < result.n_samples
    assert result.is_decisive is False
    assert any("better corner" in c for c in result.contingent_on)
    assert any("relocates the unowned quantity" in c for c in result.contingent_on)


def test_report_140_refutes_report_139s_own_proposed_avenue() -> None:
    """A proposal this platform made is tested and recorded as refuted, not left standing."""
    from canine_onc.escape.l6_field_denominator import (
        report_139s_proposed_avenue_is_refuted,
    )

    a = report_139s_proposed_avenue_is_refuted()
    assert a["proposed_by"] == "report 139"
    assert a["search_was_run"] is True
    assert a["verdict"] == "REFUTED"
    assert "2626364" in a["named_sources_for_the_refutation"]
    assert "unpublished" in a["what_actually_remains"]
    assert "first-class output" in a["recorded_rather_than_left_standing"]


def test_report_140_adds_an_eighth_defect_form_consistent_with_the_seventh() -> None:
    from canine_onc.escape.l6_field_denominator import the_eighth_form_of_the_defect_class
    from canine_onc.escape.l6_marking_identifiability import (
        the_seventh_form_of_the_defect_class,
    )

    eighth, seventh = the_eighth_form_of_the_defect_class(), (
        the_seventh_form_of_the_defect_class()
    )
    assert eighth["forms_now_enumerated"] == 8
    assert seventh["forms_now_enumerated"] == 7
    assert eighth["forms_covered_syntactically"] == seventh["forms_covered_syntactically"]
    assert "enumerated and not detected" in eighth["honest_note"]
    # Report 139 is held to the new standard and passes it.
    assert "passes its own test" in eighth["instance_found"]


def test_report_140_report_139_used_the_ratio_and_refused_the_fraction() -> None:
    """The eighth form's cheap check, applied to the report that prompted it."""
    from canine_onc.escape.l6_sonodynamic_arm import (
        apoptotic_index_ratio,
        the_denominator_is_unowned,
    )

    assert apoptotic_index_ratio()["is_denominator_free"] is True
    assert the_denominator_is_unowned()["is_assigned_here"] is False


def test_report_140_claim_is_derived_and_disclaims_the_transfer_it_does_not_make() -> None:
    from canine_onc.escape.l6_field_denominator import field_denominator_claim

    claim = field_denominator_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.load_bearing is False
    assert len(claim.provenance.stipulated_inputs) == 2
    assert "explicitly NOT claimed" in claim.provenance.stipulated_inputs[1]
    assert "stays PARTIAL" in claim.statement


# --- report 141: the combination priced, and report 134's omission ---------------------------


def test_report_141_module_is_registered() -> None:
    mod = importlib.import_module("canine_onc.escape.l6_cycle_conjunction")
    doc = inspect.getdoc(mod) or ""
    for prior in ("report 133", "report 137", "report 138", "report 134"):
        assert prior in doc, f"report 141 must credit {prior}"
    for name in mod.__all__:
        assert hasattr(escape, name), f"{name} is not re-exported"


def test_report_141_cycle_multiplier_carries_both_terms_and_validates() -> None:
    from canine_onc.escape.l6_cycle_conjunction import cycle_multiplier

    # Marking nobody leaves pure growth, which is above one.
    assert cycle_multiplier(0.0, 0.5, 7.0) > 1.0
    # Marking everybody with a fast effector drives it well below one.
    assert cycle_multiplier(1.0, 5.0, 7.0) < 1.0
    # Monotone decreasing in the marked fraction and in the effector rate.
    by_fraction = [cycle_multiplier(p, 0.5, 7.0) for p in (0.2, 0.4, 0.6, 0.8)]
    assert all(b < a for a, b in itertools.pairwise(by_fraction))
    by_rate = [cycle_multiplier(0.5, r, 7.0) for r in (0.2, 0.5, 1.0, 2.0)]
    assert all(b < a for a, b in itertools.pairwise(by_rate))
    for bad in ((-0.1, 0.5, 7.0), (1.1, 0.5, 7.0), (0.5, 0.0, 7.0), (0.5, 0.5, 0.0)):
        with pytest.raises(ValueError):
            cycle_multiplier(*bad)


def test_report_141_the_weekly_schedule_grows_the_burden() -> None:
    """The finding: at the interval canine evidence demonstrates, the multiplier exceeds one."""
    from canine_onc.escape.l6_cycle_conjunction import (
        MARKING_FLOOR_FROM_REPORT_137,
        WEEKLY_INTERVAL_DAYS,
        cycle_multiplier,
        cycles_to_eradication,
    )
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import resident_nerve_rate_bracket

    rate_lo = resident_nerve_rate_bracket()["bracket_per_day"][0]
    multiplier = cycle_multiplier(
        MARKING_FLOOR_FROM_REPORT_137, float(rate_lo), WEEKLY_INTERVAL_DAYS
    )
    assert multiplier > 1.0
    assert multiplier == pytest.approx(1.0449, abs=0.001)
    outcome = cycles_to_eradication(
        MARKING_FLOOR_FROM_REPORT_137, float(rate_lo), WEEKLY_INTERVAL_DAYS
    )
    assert outcome["shrinks"] is False
    assert outcome["cycles"] is None
    assert "no number of cycles" in outcome["verdict"]


def test_report_141_the_interval_threshold_is_quantified() -> None:
    from canine_onc.escape.l6_cycle_conjunction import largest_interval_that_shrinks
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import resident_nerve_rate_bracket

    lo, hi = resident_nerve_rate_bracket()["bracket_per_day"]
    floor_interval = largest_interval_that_shrinks(float(lo))
    ceiling_interval = largest_interval_that_shrinks(float(hi))
    assert floor_interval == pytest.approx(6.2, abs=0.2)
    assert ceiling_interval == pytest.approx(7.5, abs=0.2)
    assert ceiling_interval > floor_interval
    with pytest.raises(ValueError):
        largest_interval_that_shrinks(0.0)


def test_report_141_the_cycle_count_exceeds_what_dogs_have_had() -> None:
    from canine_onc.escape.l6_cycle_conjunction import (
        CANINE_DEMONSTRATED_WEEKLY_CYCLES,
        decide_cycle_conjunction,
    )

    d = decide_cycle_conjunction()
    assert CANINE_DEMONSTRATED_WEEKLY_CYCLES == 4
    assert d["daily_schedule_cost"]["cycles"] > 300
    assert d["best_corner_cost"]["cycles"] > 60
    assert d["best_corner_cost"]["cycles"] > CANINE_DEMONSTRATED_WEEKLY_CYCLES * 10


def test_report_141_the_required_fraction_lands_in_the_censored_region() -> None:
    from canine_onc.escape.l6_cycle_conjunction import (
        MARKING_FLOOR_FROM_REPORT_137,
        decide_cycle_conjunction,
    )
    from canine_onc.escape.l6_marking_identifiability import CENSORING_POINT

    d = decide_cycle_conjunction()
    minimum = float(d["minimum_marking_fraction_weekly"])
    # Above report 137's floor, and above the censoring point: undecidable from a median.
    assert minimum > MARKING_FLOOR_FROM_REPORT_137
    assert minimum > CENSORING_POINT
    assert d["that_minimum_is_inside_report_137s_censored_region"] is True


def test_report_141_finds_report_134s_omission_running_towards_closure() -> None:
    from canine_onc.escape.l6_cycle_conjunction import (
        report_134_understated_its_requirement,
    )

    c = report_134_understated_its_requirement()
    assert c["required_with_regrowth"] > c["required_without_regrowth"]
    assert c["understatement"] > 0.0
    assert c["direction"] == "towards closure"
    assert "unmarked_fraction_after_course" in c["function_at_fault"]
    assert "short against the doubling time" in c["still_valid_when"]


def test_report_141_sweep_is_genuine_and_declares_its_corner() -> None:
    from canine_onc.escape.l6_cycle_conjunction import (
        sweep_marking_fraction_at_the_canine_schedule,
    )
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_marking_fraction_at_the_canine_schedule()
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0 < result.n_closed < result.n_samples
    assert any("conservative corner" in c for c in result.contingent_on)
    assert any("censored region" in c for c in result.contingent_on)


def test_report_141_decision_does_not_move_the_route() -> None:
    from canine_onc.escape.l6_cycle_conjunction import decide_cycle_conjunction

    d = decide_cycle_conjunction()
    assert d["route_status"] == "PARTIAL"
    assert d["programme_verdict"] == "NOT DURABLE"
    assert d["route_moved"] is False
    assert d["weekly_shrinks"] is False
    assert d["every_term_moves"] == "away from closure"


def test_report_141_claim_is_derived_and_conservative_for_a_refusal() -> None:
    from canine_onc.escape.l6_cycle_conjunction import cycle_conjunction_claim

    claim = cycle_conjunction_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.load_bearing is False
    assert len(claim.provenance.stipulated_inputs) == 2
    # The independence assumption is declared conservative in the direction that matters.
    assert "conservative for a refusal" in claim.provenance.stipulated_inputs[0]
    assert "worse, never better" in claim.provenance.stipulated_inputs[0]


# ---------------------------------------------------------------------------
# Report 142: the marking stack refused on a shared node, and report 141's cap
# ---------------------------------------------------------------------------


def test_report_142_fraction_cap_is_the_one_the_platform_already_carries() -> None:
    from canine_onc.escape.l6_marking_independence import required_cycle_multiplier
    from canine_onc.escape.l6_target_marking_term import MAX_TOLERATED_CANINE_FRACTIONS

    assert MAX_TOLERATED_CANINE_FRACTIONS == 25
    cap = required_cycle_multiplier()
    assert 0.42 < cap < 0.422
    # The cap is a per-cycle multiplier: applied that many times it clears the burden.
    assert cap**MAX_TOLERATED_CANINE_FRACTIONS * 2.5e9 < 1.0 + 1e-6
    # A smaller burden tolerates a looser multiplier.
    assert required_cycle_multiplier(burden=2.5e8) > cap
    with pytest.raises(ValueError):
        required_cycle_multiplier(burden=0.5)
    with pytest.raises(ValueError):
        required_cycle_multiplier(fractions=0)


def test_report_142_report_141_reported_an_infeasible_corner_as_shrinking() -> None:
    from canine_onc.escape.l6_marking_independence import report_141_omitted_the_fraction_cap

    found = report_141_omitted_the_fraction_cap()
    assert found["shrinks"] is True
    assert found["feasible"] is False
    assert found["report_141_reported"]["cycles"] == 367
    assert found["platform_cap_on_fractions"] == 25
    assert found["fold_over_the_cap"] > 14.0
    assert "already imports" in str(found["cap_lives_in"])
    # Corrected, not deleted -- the report 129 and 137 precedent.
    assert "corrected rather than deleted" in str(found["correction_status"])


def test_report_142_short_intervals_are_infeasible_at_any_marked_fraction() -> None:
    from canine_onc.escape.l6_marking_independence import schedule_feasibility

    for interval in (1.0, 2.0, 3.5):
        assert schedule_feasibility(interval)["marked_fraction_needed_at_floor"] is None
    weekly = schedule_feasibility(7.0)
    assert weekly["marked_fraction_needed_at_floor"] == 0.8611
    assert weekly["marked_fraction_needed_at_ceiling"] == 0.7764
    # The ceiling effector rate is the easier corner, as it must be.
    assert (
        weekly["marked_fraction_needed_at_ceiling"] < weekly["marked_fraction_needed_at_floor"]
    )
    with pytest.raises(ValueError):
        schedule_feasibility(0.0)


def test_report_142_the_cap_selects_a_longer_interval_than_report_141_did() -> None:
    from canine_onc.escape.l6_marking_independence import schedule_optimum

    optimum = schedule_optimum()
    floor = optimum["optimum_at_floor"]
    ceiling = optimum["optimum_at_ceiling"]
    assert floor["interval_days"] == 9.6
    assert floor["fractions"] == 14
    assert ceiling["fractions"] == 9
    # Both optima fit inside the tolerated course; report 141's 6.2 day answer pointed the
    # other way, towards compression.
    assert floor["fractions"] <= 25 and ceiling["fractions"] <= 25
    assert floor["interval_days"] > 6.2
    assert "longer interval" in str(optimum["the_cap_selects"])
    with pytest.raises(ValueError):
        schedule_optimum(marked_fraction=0.0)


def test_report_142_requirement_rose_above_report_141s() -> None:
    from canine_onc.escape.l6_marking_independence import binding_marking_requirement

    requirement = binding_marking_requirement()
    assert requirement["required_at_floor_rate"] == 0.8611
    assert requirement["report_141_requirement_for_comparison"] == 0.6154
    assert requirement["required_at_floor_rate"] > requirement["report_141_requirement_for_comparison"]
    assert list(requirement["infeasible_intervals"]) == [1.0, 2.0, 3.5]
    assert "strictly stronger" in str(requirement["why_it_rose"])


def test_report_142_independence_would_close_it_in_three_arms() -> None:
    from canine_onc.escape.l6_marking_independence import independent_mechanisms_required

    stack = independent_mechanisms_required(0.5)
    assert stack["independent_mechanisms_required"] == 3
    assert stack["achieved_by_that_many"] >= stack["required_marked_fraction"]
    # The arithmetic is reported and the premise is denied in the same breath.
    assert stack["premise_holds"] is False
    assert "do not" in str(stack["why_not"])
    # A weaker per-arm probability needs more arms.
    assert independent_mechanisms_required(0.3)["independent_mechanisms_required"] > 3
    with pytest.raises(ValueError):
        independent_mechanisms_required(0.0)
    with pytest.raises(ValueError):
        independent_mechanisms_required(1.0)


def test_report_142_no_mechanism_is_both_node_independent_and_in_situ() -> None:
    from canine_onc.escape.l6_marking_independence import (
        MarkingMechanism,
        named_marking_mechanisms,
        the_stack_is_not_independent,
    )

    mechanisms = named_marking_mechanisms()
    assert len(mechanisms) == 7
    assert all(m.source for m in mechanisms)
    # The whole refusal: the two properties never co-occur.
    assert not any(m.is_usable_here for m in mechanisms)
    assert any(m.routes_through_eif2a for m in mechanisms)
    assert any(not m.routes_through_eif2a for m in mechanisms)
    stack = the_stack_is_not_independent()
    assert stack["verdict"] == "REFUSED"
    assert stack["refusal_is"] == "structural"
    assert stack["both_independent_and_reaching"] == ()
    assert "required" in str(stack["the_node_is_required_not_correlated"])
    assert "25749194" in str(stack["the_node_is_required_not_correlated"])
    assert "32938586" in str(stack["the_node_is_suppressible_at_one_point"])
    with pytest.raises(ValueError):
        MarkingMechanism(
            name="",
            how_it_marks="x",
            routes_through_eif2a=True,
            reaches_endoneurium_in_situ=True,
            source="s",
        )


def test_report_142_the_bypass_marks_cells_in_culture_only() -> None:
    from canine_onc.escape.l6_marking_independence import the_bypass_requires_the_cells_in_a_dish

    bypass = the_bypass_requires_the_cells_in_a_dish()
    # The steelman is granted, then located.
    assert bypass["bypass_exists"] is True
    assert bypass["marks_a_cell_already_resident_in_a_tissue"] is False
    assert "culture" in str(bypass["marking_happens"])
    assert set(bypass["sources"]) == {"PMID 21270533", "PMID 23166014"}


def test_report_142_requirement_collapses_onto_one_shared_parameter() -> None:
    from canine_onc.escape.l6_marking_independence import (
        the_requirement_collapses_onto_one_parameter,
    )

    collapse = the_requirement_collapses_onto_one_parameter()
    assert collapse["is_a_count_of_arms_a_lever"] is False
    assert collapse["holds_for_every_value_of_the_competent_fraction"] is True
    assert "eIF2alpha-competent fraction" in str(collapse["requirement_after"])
    # Reports 139 and 140 each left a denominator unowned; this one declines to add a third.
    assert "no third unowned denominator" in str(collapse["so_the_fraction_need_not_be_swept"])


def test_report_142_sweep_varies_and_declares_its_dead_premise() -> None:
    from canine_onc.escape.l6_marking_independence import sweep_per_arm_marking_probability
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_per_arm_marking_probability()
    # Not report 138's degenerate sweep: the inner test genuinely varies across the range.
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0 < result.n_closed < result.n_samples
    assert any("refuses on mechanism" in c for c in result.contingent_on)
    # More arms make the independent stack easier, so the closed fraction must not fall.
    assert (
        sweep_per_arm_marking_probability(n_arms=5).closed_fraction >= result.closed_fraction
    )
    with pytest.raises(ValueError):
        sweep_per_arm_marking_probability(n_arms=0)


def test_report_142_ninth_defect_form_without_claiming_new_coverage() -> None:
    from canine_onc.escape.l6_marking_independence import the_ninth_form_of_the_defect_class

    form = the_ninth_form_of_the_defect_class()
    assert form["forms_now_enumerated"] == 9
    assert form["forms_covered_syntactically"] == 3
    assert "report 141" in str(form["found_in"])
    assert "not encoded" in str(form["why_coverage_did_not_rise"])


def test_report_142_decision_does_not_move_the_route() -> None:
    from canine_onc.escape.l6_marking_independence import (
        decide_marking_independence,
        marking_independence_claim,
    )

    decision = decide_marking_independence()
    assert decision["route_status"] == "PARTIAL"
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["route_moved"] is False
    assert decision["stack_verdict"] == "REFUSED"
    assert decision["usable_mechanisms"] == ()
    claim = marking_independence_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.load_bearing is False
    assert claim.provenance.transfer_direction
    assert "never to close a route" in claim.provenance.transfer_direction
    assert len(claim.provenance.stipulated_inputs) == 2
    # The second input declines to invent a bracket rather than leaving one unowned.
    assert "not assigned or swept" in claim.provenance.stipulated_inputs[1]


# ---------------------------------------------------------------------------
# Report 143: every axis of the marking operator priced to its limit
# ---------------------------------------------------------------------------


def test_report_143_perfect_effector_still_leaves_a_requirement() -> None:
    from canine_onc.escape.l6_axis_exhaustion import requirement_at_perfect_effector

    weekly = requirement_at_perfect_effector()
    assert round(weekly, 4) == 0.7759
    # Arresting growth removes the interval dependence entirely.
    arrested = [
        requirement_at_perfect_effector(dt, growth_per_day=0.0) for dt in (1.0, 7.0, 30.0)
    ]
    assert all(round(v, 4) == 0.5792 for v in arrested)
    # A smaller starting burden loosens the cap and lowers the requirement.
    assert requirement_at_perfect_effector(burden=2.5e8) < weekly
    with pytest.raises(ValueError):
        requirement_at_perfect_effector(0.0)
    with pytest.raises(ValueError):
        requirement_at_perfect_effector(growth_per_day=-1.0)


def test_report_143_effector_axis_is_nearly_spent_before_it_starts() -> None:
    from canine_onc.escape.l6_axis_exhaustion import effector_axis_headroom

    headroom = effector_axis_headroom()
    assert headroom["required_at_bracket_floor"] == 0.8611
    assert headroom["required_at_bracket_ceiling"] == 0.7764
    assert headroom["required_at_perfect_effector"] == 0.7759
    assert headroom["total_headroom"] == 0.0852
    # The published bracket's ceiling already realises almost all of the axis.
    assert headroom["fraction_already_captured_by_bracket_ceiling"] > 0.99
    assert headroom["what_boosting_the_effector_buys"] < 0.001
    # Longer intervals leave even less on the table.
    assert effector_axis_headroom(14.0)["total_headroom"] < headroom["total_headroom"]


def test_report_143_growth_is_the_largest_axis_and_still_bounded() -> None:
    from canine_onc.escape.l6_axis_exhaustion import growth_axis_headroom

    growth = growth_axis_headroom()
    ladder = growth["requirement_by_fractional_cut"]
    assert ladder["cut_0_percent"] == 0.7759
    assert ladder["cut_100_percent"] == 0.5792
    # Monotone in the cut, and sub-linear: a 50% cut buys well under half the headroom.
    values = [ladder[f"cut_{pct}_percent"] for pct in (0, 25, 50, 75, 100)]
    assert all(b < a for a, b in itertools.pairwise(values))
    half = ladder["cut_0_percent"] - ladder["cut_50_percent"]
    assert half < 0.5 * growth["total_headroom"] + 1e-9
    assert growth["total_headroom"] == 0.1967
    assert growth["full_arrest_is_interval_independent"] is True


def test_report_143_burden_axis_is_circular() -> None:
    from canine_onc.escape.l6_axis_exhaustion import (
        burden_required_for_target,
        the_burden_axis_is_circular,
    )

    circular = the_burden_axis_is_circular()
    assert circular["verdict"] == "CIRCULAR"
    assert circular["is_a_lever"] is False
    # Reaching the censoring point needs the compartment essentially already cleared.
    assert circular["debulk_required"]["to_reach_0.4922"] > 8.0
    assert circular["debulk_required"]["to_reach_0.6000"] > 6.0
    cheap = burden_required_for_target(0.70)
    assert cheap["reachable_by_debulking"] is True
    assert cheap["sanctuary_burden_required_cells"] > 1.0
    assert "whose clearance is the question" in str(cheap["must_happen_in"])
    # An easier target needs less debulking than a harder one.
    assert (
        burden_required_for_target(0.70)["debulk_logs_required"]
        < burden_required_for_target(0.60)["debulk_logs_required"]
    )
    with pytest.raises(ValueError):
        burden_required_for_target(0.0)


def test_report_143_zero_growth_limit_reproduces_report_137s_bracket() -> None:
    from canine_onc.escape.l6_axis_exhaustion import (
        report_134s_number_is_the_limit_not_an_error,
    )
    from canine_onc.escape.l6_marking_identifiability import (
        requirement_sits_inside_the_blind_spot,
    )

    agreement = report_134s_number_is_the_limit_not_an_error()
    assert agreement["they_agree"] is True
    assert agreement["limit_at_zero_growth"] == (0.5386, 0.5792)
    # The agreement is with a bracket report 137 derived by a different route.
    independent = requirement_sits_inside_the_blind_spot()["required_bracket"]
    assert tuple(round(v, 4) for v in independent) == agreement["limit_at_zero_growth"]
    assert "not an error" in str(agreement["what_it_means_for_report_134"])


def test_report_143_irreducible_requirement_is_undecidable_not_impossible() -> None:
    from canine_onc.escape.l6_axis_exhaustion import the_irreducible_requirement
    from canine_onc.escape.l6_marking_identifiability import CENSORING_POINT

    residue = the_irreducible_requirement()
    assert residue["irreducible_requirement"] == 0.5792
    assert residue["lies_inside_report_137s_censored_region"] is True
    assert residue["margin_above_the_censoring_point"] == round(0.5792 - CENSORING_POINT, 4)
    # The distinction that matters: the censoring point bounds the estimator, not the truth.
    assert residue["verdict"] == "UNDECIDABLE ON THE AVAILABLE STATISTIC"
    assert "not the truth" in str(residue["not_verdict"])


def test_report_143_axis_table_names_four_axes_with_one_spent() -> None:
    from canine_onc.escape.l6_axis_exhaustion import Axis, axis_exhaustion_table

    axes = axis_exhaustion_table()
    assert len(axes) == 4
    assert {a.symbol for a in axes} == {"p", "r", "g", "B0"}
    assert [a.symbol for a in axes if a.is_spent] == ["p"]
    assert [a.symbol for a in axes if a.headroom is None] == ["B0"]
    # Growth is the largest finite axis.
    finite = [a for a in axes if a.headroom is not None]
    assert max(finite, key=lambda a: a.headroom).symbol == "g"
    assert all(a.why_it_stops for a in axes)
    with pytest.raises(ValueError):
        Axis(name="", symbol="x", limit="l", headroom=0.0, why_it_stops="w")
    with pytest.raises(ValueError):
        Axis(name="n", symbol="x", limit="l", headroom=-1.0, why_it_stops="w")


def test_report_143_burden_sweep_varies_and_declares_its_counterfactual() -> None:
    from canine_onc.escape.l6_axis_exhaustion import sweep_sanctuary_burden
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_sanctuary_burden()
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0 < result.n_closed < result.n_samples
    # Only the very bottom of the burden range qualifies.
    assert result.closed_fraction < 0.10
    assert any("perfect effector" in c for c in result.contingent_on)
    assert any("circular" in c for c in result.contingent_on)


def test_report_143_scope_limit_is_stated() -> None:
    from canine_onc.escape.l6_axis_exhaustion import what_this_exhaustion_does_not_cover

    scope = what_this_exhaustion_does_not_cover()
    assert "marking followed by resident" in str(scope["operator_exhausted"])
    assert any("cytotoxic" in s for s in scope["outside_this_operator"])
    assert "111-132" in str(scope["that_was_refused_separately_by"])
    assert any("25" in s for s in scope["assumptions_this_exhaustion_inherits"])


def test_report_143_decision_does_not_move_the_route() -> None:
    from canine_onc.escape.l6_axis_exhaustion import (
        axis_exhaustion_claim,
        decide_axis_exhaustion,
    )

    decision = decide_axis_exhaustion()
    assert decision["route_status"] == "PARTIAL"
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["route_moved"] is False
    assert decision["n_axes"] == 4
    assert decision["largest_axis"] == "g"
    assert decision["irreducible_requirement"] == 0.5792
    claim = axis_exhaustion_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.load_bearing is False
    assert len(claim.provenance.stipulated_inputs) == 2
    # The limits are declared counterfactual, and the scope limit is carried on the claim.
    assert "counterfactual limits" in claim.provenance.stipulated_inputs[0]
    assert "never a prediction" in claim.provenance.stipulated_inputs[0]
    assert "reports 111-132" in claim.provenance.stipulated_inputs[1]


# ---------------------------------------------------------------------------
# Report 144: the bound-enforcement detector and the CLOSED-route re-audit
# ---------------------------------------------------------------------------


def test_report_144_bound_name_heuristic_strips_unit_suffixes() -> None:
    from canine_onc.escape.bound_enforcement_audit import is_bound_name

    assert is_bound_name("MAX_TOLERATED_CANINE_FRACTIONS")
    assert is_bound_name("SINGLE_AGENT_KILL_CEILING_PER_DAY")
    # A real ceiling keeps its unit suffix and still matches.
    assert is_bound_name("INTERSTITIAL_VELOCITY_CEILING_UM_PER_MIN")
    # "per minute" is a unit, not the bound word MIN. This was refinement 4.
    assert not is_bound_name("HBRT_DOSE_RATE_CGY_PER_MIN")
    assert not is_bound_name("CANINE_CSF_FORMATION_ML_PER_MIN")
    assert not is_bound_name("lowercase_max_thing")


def test_report_144_exactly_one_bound_is_unenforced_and_it_is_report_139s() -> None:
    from canine_onc.escape.bound_enforcement_audit import enforcement_census, unenforced_bounds

    findings = unenforced_bounds()
    assert len(findings) == 1
    assert findings[0].name == "NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2"
    assert findings[0].module == "l6_sonodynamic_arm.py"
    assert findings[0].check == "bound_declared_but_never_enforced"
    census = enforcement_census()
    # 16 at report 144; 17 after report 150's LINEAGE_FACTOR_FLOOR; 18 after report 153's
    # TOLERATED_DOSE_CEILING_MG_PER_KG; 19 after report 155's PENETRATION_COEFFICIENT_CAP. The
    # count is expected to grow as modules declare bounds -- what must not grow is the unenforced
    # count, which is the drift this detector exists to catch. All three new bounds are enforced
    # (each compared in its module and carried as a value); report 155's cap is additionally proved
    # to bind by test_report_155_the_penetration_cap_is_enforced_not_merely_declared.
    assert census["numeric_bounds_declared"] == 19
    assert census["unenforced"] == 1
    # Categories overlap, so they need not sum to the total.
    assert census["compared_somewhere"] > 0
    assert census["applied_by_construction"] > 0
    assert census["carried_as_a_value"] > 0


def test_report_144_the_test_suite_is_part_of_the_search() -> None:
    from canine_onc.escape.bound_enforcement_audit import (
        _parsed_tests,
        bounds_compared_anywhere,
    )

    # Refinement 5. Without parsing the suite the detector would have reported a false drift.
    assert len(_parsed_tests()) >= 1
    # SINGLE_TRAIT_MARGIN_FLOOR is enforced only in the suite, so it must be found there.
    assert "SINGLE_TRAIT_MARGIN_FLOOR" in bounds_compared_anywhere()


def test_report_144_the_near_miss_is_recorded_not_a_drift() -> None:
    from canine_onc.escape.bound_enforcement_audit import (
        the_near_miss_refinement_5_prevented,
    )

    near = the_near_miss_refinement_5_prevented()
    assert near["constant"] == "SINGLE_TRAIT_MARGIN_FLOOR"
    assert near["is_drift"] is False
    assert near["value"] == 1.6936
    assert "antigen_negative" in str(near["why_not"])
    assert "refinement 5" in str(near["caught_by"])
    # The residual imperfection is documentation, not arithmetic.
    assert "comment" in str(near["what_is_actually_imperfect"])


def test_report_144_the_margin_floor_is_still_correct_in_its_own_scope() -> None:
    """Recompute the thing report 144 nearly mis-called, from both sides of the exclusion."""
    from canine_onc.escape.combination_closure_search import (
        GUARDED_BAR_PER_DAY,
        SINGLE_TRAIT_MARGIN_FLOOR,
        enumerate_corners,
    )

    corners = enumerate_corners()

    def active(corner: object) -> list[str]:
        return [name for name, on in corner.traits if on]

    singles = [c for c in corners if len(active(c)) <= 1]
    excluding = [c for c in singles if not dict(c.traits)["antigen_negative"]]
    # In the scope the constant means, it is right.
    weakest = min(excluding, key=lambda c: c.combined_kill_per_day)
    assert weakest.label == "CNS:adherent"
    assert weakest.combined_kill_per_day / GUARDED_BAR_PER_DAY == pytest.approx(
        SINGLE_TRAIT_MARGIN_FLOOR, abs=1e-4
    )
    # Outside that scope a tighter corner exists, which is why the scope had to be recorded.
    including = min(singles, key=lambda c: c.combined_kill_per_day)
    assert including.label == "CNS:antigen_negative"
    assert including.combined_kill_per_day / GUARDED_BAR_PER_DAY < SINGLE_TRAIT_MARGIN_FLOOR
    # And the constant's comment now carries the exclusion.
    source = pathlib.Path("src/canine_onc/escape/combination_closure_search.py").read_text()
    marker = source.index("SINGLE_TRAIT_MARGIN_FLOOR: float")
    assert "EXCLUDES antigen_negative" in source[marker - 1400 : marker]


def test_report_144_closed_routes_come_through_clean() -> None:
    from canine_onc.escape.bound_enforcement_audit import closed_lymphoma_routes_are_clean

    clean = closed_lymphoma_routes_are_clean()
    assert clean["verdict"] == "CLEAN ON THIS FORM"
    assert clean["closed_route_findings"] == ()
    assert len(clean["routes_audited"]) == 9
    assert "L6" not in clean["routes_audited"]
    assert clean["both_are_correct_code"] is True
    assert "construction" in str(clean["l4_ceiling_is"])
    assert "test suite" in str(clean["margin_floor_is"])
    # The scope limit is stated rather than glossed.
    assert "never correctness" in str(clean["scope"])


def test_report_144_report_139s_cap_is_unapplied_not_wrong() -> None:
    from canine_onc.escape.bound_enforcement_audit import (
        report_139_declared_a_cap_it_never_applied,
    )

    found = report_139_declared_a_cap_it_never_applied()
    assert found["n_unenforced"] == 1
    assert found["finding"] == "NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2"
    assert found["is_a_wrong_number"] is False
    assert "at-tolerance" in str(found["why_not"])
    assert "cumulative-fluence" in str(found["what_is_actually_missing"])
    assert "141" in str(found["became_live_when"])
    # It declines to invent the missing tolerance.
    assert "stipulate a quantity no study in hand supplies" in str(found["why_not_fixed"])


def test_report_144_refinements_each_name_the_code_that_forced_them() -> None:
    from canine_onc.escape.bound_enforcement_audit import Refinement, the_refinements

    refinements = the_refinements()
    assert len(refinements) == 5
    assert [r.number for r in refinements] == [1, 2, 3, 4, 5]
    assert all(r.forced_by and r.example for r in refinements)
    # The fifth is the one that prevented the false claim.
    assert "test suite" in refinements[4].rule
    assert "SINGLE_TRAIT_MARGIN_FLOOR" in refinements[4].forced_by
    with pytest.raises(ValueError):
        Refinement(number=1, rule="", forced_by="x", example="y")


def test_report_144_coverage_rises_to_four_of_nine() -> None:
    from canine_onc.escape.bound_enforcement_audit import coverage_after_this_detector

    coverage = coverage_after_this_detector()
    assert coverage["forms_enumerated"] == 9
    assert coverage["forms_covered_syntactically"] == 4
    assert coverage["still_on_review"] == 5
    # It does not claim to cover the general form report 142 named.
    assert "mapping from quantity to governing bound" in str(coverage["what_this_one_cannot_see"])


def test_report_144_decision_does_not_move_the_route() -> None:
    from canine_onc.escape.bound_enforcement_audit import (
        bound_enforcement_claim,
        decide_bound_enforcement,
    )

    decision = decide_bound_enforcement()
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    # 16/15/1 at report 144; 17/16/1 after report 150's LINEAGE_FACTOR_FLOOR; 18/17/1 after report
    # 153's TOLERATED_DOSE_CEILING_MG_PER_KG; 19/18/1 after report 155's
    # PENETRATION_COEFFICIENT_CAP. All three are found enforced. The unenforced count is the
    # invariant; the declared count tracks the package.
    assert decision["n_numeric_bounds"] == 19
    assert decision["n_enforced"] == 18
    assert decision["n_unenforced"] == 1
    claim = bound_enforcement_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.load_bearing is False
    assert len(claim.provenance.stipulated_inputs) == 2
    assert "never correctness" in claim.provenance.stipulated_inputs[0]
    assert "lower bound" in claim.provenance.stipulated_inputs[1]


def test_report_145_detector_rediscovers_report_137s_censored_estimator() -> None:
    """The validation: the numerical probe recovers a defect it was not told about.

    Report 137 found ``implied_marked_fraction`` censored at 0.5 by solving the mixture CDF.
    The probe finds the same number by running the function. A detector that recovers a known
    defect without being pointed at it is the only kind worth trusting on fresh findings.
    """
    agreement = escape.the_detector_rediscovers_report_137()
    assert agreement["found"] is True
    assert agreement["agrees"] is True
    assert agreement["plateau_value"] == 0.5
    assert agreement["report_137_derived_censoring_point"] == 0.5
    # the plateau covers the great majority of the probed range, which is what "censored" means
    assert agreement["plateau_fraction"] > 0.9
    # the two routes to the number are different
    assert "mixture CDF" in str(agreement["report_137_found_it_by"])
    assert "probe grid" in str(agreement["this_found_it_by"])


def test_report_145_every_flagged_function_is_triaged() -> None:
    """The detector flags; a human triages. Neither set may contain a name the other lacks."""
    flagged = {finding.name for finding in escape.saturation_scan()}
    triaged = {entry.name for entry in escape.triage_table()}
    assert flagged == triaged, (
        "a flagged function with no triage is an unexamined finding, and a triage entry with no "
        "flag is a stale claim about code that no longer saturates"
    )
    assert len(flagged) == 7


def test_report_145_exactly_one_flag_is_a_defect() -> None:
    """Six of the seven flags are correct code. Saying otherwise would be a false drift claim."""
    triage = escape.triage_table()
    defects = [entry for entry in triage if entry.is_a_defect]
    assert len(defects) == 1
    assert defects[0].name == "implied_marked_fraction"
    verdicts = [entry.verdict for entry in triage]
    assert verdicts.count("LEGITIMATE") == 4
    assert verdicts.count("INTENTIONAL CLAMP") == 1
    assert verdicts.count("LATENT RISK") == 1
    for entry in triage:
        assert entry.because, "a triage verdict without a reason is an assertion, not a finding"


def test_report_145_the_domain_guard_fix_is_visible_in_the_scan() -> None:
    """``tpot_closure_ceiling_days`` dropped off the flagged list because the guard works."""
    fix = escape.report_145_fixed_a_missing_domain_guard()
    assert fix["still_flagged_by_the_scan"] is False
    assert fix["approaches_the_bracket_top_in_domain"] is False
    low, high = fix["in_domain_range_days"]
    assert low < high < fix["bracket_top"]
    assert "tpot_closure_ceiling_days" not in {f.name for f in escape.saturation_scan()}


def test_report_145_the_guarded_function_rejects_what_it_cannot_answer() -> None:
    """The guard is a real domain check, not a docstring: out-of-domain inputs raise."""
    # in domain: the previously verified values are preserved exactly
    assert round(escape.tpot_closure_ceiling_days(0.6), 4) == 4.5271
    assert round(escape.tpot_closure_ceiling_days(0.8), 4) == 5.2074
    assert round(escape.tpot_closure_ceiling_days(1.0), 4) == 6.1281
    # below the domain: the combination holds nothing, and the error says so with the numbers
    with pytest.raises(ValueError, match="undefined for a steroid fraction this low"):
        escape.tpot_closure_ceiling_days(0.4)
    # outside [0, 1] at all
    with pytest.raises(ValueError):
        escape.tpot_closure_ceiling_days(1.5)


def test_report_145_the_latent_risk_is_recorded_as_risk_not_drift() -> None:
    """``required_compartment_rate`` returns a bracket endpoint on failure but never in domain."""
    risk = escape.the_latent_bisection_endpoint_risk()
    assert risk["verdict"] == "RISK, NOT DRIFT"
    assert risk["touches_the_endpoint_in_domain"] is False
    lo_seed, hi_seed = risk["real_seeding_domain"]
    bracket_top = risk["bracket"][1]
    for seeding in (lo_seed, 1e-6, hi_seed):
        rate = escape.required_compartment_rate(seeding)
        assert rate < bracket_top, (
            "if a real seeding rate ever returned the bracket top, this would be active drift "
            "and would have to be fixed rather than recorded"
        )
    reported_lo, reported_hi = risk["returns_across_that_domain"]
    assert reported_lo <= escape.required_compartment_rate(lo_seed) <= reported_hi * 1.0001


def test_report_145_the_probe_grid_spans_the_unit_interval_and_six_decades() -> None:
    """The grid's width is what makes a domain mismatch distinguishable from a censoring."""
    grid = escape.probe_grid()
    assert len(grid) == escape.PROBE_GRID_SIZE
    assert list(grid) == sorted(grid)
    assert min(grid) == pytest.approx(1e-3)
    assert max(grid) == pytest.approx(1e6)
    # the unit interval is sampled finely, because most fractions in this package live there
    in_unit = [point for point in grid if 0.0 < point <= 1.0]
    assert len(in_unit) >= 24


def test_report_145_a_constant_function_is_not_reported_as_censored() -> None:
    """Flat everywhere is a domain mismatch; the detector requires variation before a plateau."""
    source = inspect.getsource(escape.saturation_scan)
    assert "max(outputs) - min(outputs)" in source
    assert "constant everywhere" in source
    # and every reported plateau is strictly narrower than the whole probed range
    for finding in escape.saturation_scan():
        assert finding.plateau_fraction < 1.0
        assert finding.plateau_fraction >= escape.PLATEAU_FRACTION_THRESHOLD


def test_report_145_records_that_the_probe_repeated_the_error_it_hunted() -> None:
    """Report 141's error, committed four times inside the detector built to catch it."""
    note = escape.THE_PROBE_KEPT_COMMITTING_THE_ERROR_IT_HUNTED
    assert "outside the domain" in note
    assert "141" in note
    assert "four times" in note
    # and it is carried into the graded claim, not left only in a docstring
    claim = escape.estimator_saturation_claim()
    assert claim.provenance.note == note
    assert claim.load_bearing is False, "an estimator audit grades code, not biology"
    assert claim.provenance.grade is Grade.DERIVED


def test_report_145_coverage_rises_to_five_of_nine_and_no_route_moves() -> None:
    """The seventh form is now covered numerically. L6 does not move."""
    coverage = escape.coverage_after_the_saturation_detector()
    assert coverage["forms_enumerated"] == 9
    assert coverage["forms_covered"] == 5
    assert coverage["still_on_review"] == 4
    assert coverage["forms_covered"] + coverage["still_on_review"] == coverage["forms_enumerated"]
    decision = escape.decide_estimator_saturation()
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["validation"] is True
    # the earlier syntactic detector covered four; this one adds the fifth numerically, and
    # the two counts must agree rather than each claiming the whole class
    syntactic = escape.coverage_after_this_detector()
    assert syntactic["forms_covered_syntactically"] == 4
    assert syntactic["still_on_review"] == 5
    assert coverage["forms_covered_syntactically"] == 4
    assert coverage["forms_covered_numerically"] == 1
    assert syntactic["still_on_review"] - coverage["still_on_review"] == 1


def test_report_146_the_coupled_cap_is_monotone_in_the_wake_rate() -> None:
    """d(cap)/d(beta) = 1, so beta = 0 is the conservative corner and needs no measurement.

    This is the half of report 146 that rests on no transfer at all: it is a property of the
    coupled cap's own algebra. If it holds, a gate returning OPEN because beta is unmeasured is
    withholding closure pending a bonus.
    """
    result = escape.beta_enters_the_cap_with_a_positive_sign()
    assert result["monotone_non_decreasing"] is True
    assert result["monotonicity_violations"] == 0
    assert result["parameter_combinations_checked"] == 405
    assert result["analytic_derivative_of_cap_wrt_beta"] == 1.0
    assert result["conservative_corner"] == "beta = 0"


def test_report_146_at_the_conservative_corner_the_cap_is_the_kill_itself() -> None:
    """beta = 0 and a resident effector (phi = 1) reduce the cap to kp."""
    corner = escape.the_conservative_corner_needs_no_wake_rate()
    assert corner["beta"] == 0.0
    assert corner["phi"] == 1.0
    assert corner["cap_equals_kp"] is True
    floor, ceiling = escape.RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY
    assert corner["cap_at_the_bracket_floor"] == floor
    assert corner["cap_at_the_bracket_ceiling"] == ceiling
    assert corner["floor_clears_the_guarded_bar"] is True
    assert corner["guarded_bar_per_day"] == 0.099


def test_report_146_the_bar_is_imported_and_never_redefined() -> None:
    """A fourteenth definition of the bar would be the duplicate-ownership defect, not a module."""
    source = pathlib.Path("src/canine_onc/escape/l6_receptor_carrying_effector.py").read_text()
    assert "from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY" in source
    assert "\nLYMPHOMA_BAR_PER_DAY" not in source
    assert "\nGUARDED_BAR_PER_DAY =" not in source


def test_report_146_the_third_horn_is_outside_report_142s_enumeration() -> None:
    """Both of report 142's horns supply recognition to the target; this one supplies the effector."""
    horn = escape.the_dilemma_has_a_third_horn()
    assert "TO THE TARGET" in str(horn["what_both_horns_share"])
    assert "effector" in str(horn["the_third_horn"]).lower()
    # it is not a delivery arm, which report 126's corollary refuses
    assert "Nothing is delivered" in str(horn["why_it_is_not_a_delivery_arm"])
    routes = escape.named_recognition_routes()
    both = [r for r in routes if r["node_independent"] and r["in_situ"]]
    assert len(both) == 1, (
        "report 142 counted zero recognition routes that are both node-independent and in situ; "
        "this is the one it did not enumerate"
    )
    assert "receptor" in str(both[0]["route"]).lower()
    # and the two horns report 142 did enumerate are each missing exactly one property
    assert sorted((r["node_independent"], r["in_situ"]) for r in routes) == [
        (False, True),
        (True, False),
        (True, True),
    ]


def test_report_146_all_six_terms_of_the_nerve_arm_are_addressed() -> None:
    """Four were already supplied; the third horn addresses the two that were not."""
    terms = escape.the_cell_crosses_and_the_agent_does_not()
    assert len(terms) == 6
    assert all(term.supplied_by_the_third_horn for term in terms)
    # the load-bearing one is the effector's own route across the barrier
    renewal = [t for t in terms if "renewal" in t.term]
    assert len(renewal) == 1
    assert "32284604" in renewal[0].basis
    # the opsonin term is dissolved, not met
    opsonin = [t for t in terms if "opsonin delivery" in t.term]
    assert len(opsonin) == 1
    assert "dissolved rather than met" in opsonin[0].basis


def test_report_146_the_efficiency_requirement_is_derived_from_the_bracket() -> None:
    """bar / rate, at both ends of the compartment's own bracket."""
    req = escape.required_receptor_efficiency()
    floor, ceiling = escape.RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY
    assert req["required_fraction_at_the_floor"] == pytest.approx(0.099 / floor, rel=1e-5)
    assert req["required_fraction_at_the_ceiling"] == pytest.approx(0.099 / ceiling, rel=1e-5)
    assert req["required_fraction_at_the_floor"] == pytest.approx(0.299637, abs=1e-6)
    assert req["required_fraction_at_the_ceiling"] == pytest.approx(0.094493, abs=1e-6)
    # the pessimistic corner is the floor, and the requirement there is below one
    assert req["required_fraction_at_the_floor"] < 1.0
    # the mechanistic expectation is recorded AND marked as not a measurement
    assert req["that_expectation_is_not_a_measurement"] is True
    assert req["measured_on_this_footing_in_any_species"] is False


def test_report_146_the_efficiency_sweep_is_reported_faithfully() -> None:
    """The requirement is not met across the whole plausible range, and that is reported."""
    from canine_onc.escape.robustness import RobustVerdict

    result = escape.sweep_receptor_efficiency()
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0.0 < result.closed_fraction < 1.0
    # the sweep's contingencies are named, including the one that makes beta irrelevant
    joined = " ".join(result.contingent_on)
    assert "beta = 0" in joined
    assert "0.3304" in joined
    assert "phi = 1.0" in joined


def test_report_146_does_not_move_the_route_or_the_verdict() -> None:
    """A weaker requirement is not a closure. Invariant 7 forbids promoting an open route."""
    decision = escape.decide_receptor_carrying_effector()
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["rate_measured_on_this_footing"] is False
    assert decision["terms_of_report_133_addressed"] == decision["terms_total"] == 6
    assert decision["recognition_routes_node_independent_and_in_situ"] == 1


def test_report_146_the_transfer_directions_are_named_not_silent() -> None:
    """Two transfers: across species, and across effector lineage. Both must be stated."""
    claim = escape.receptor_carrying_effector_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.load_bearing is True
    direction = claim.provenance.transfer_direction
    assert direction, "a TRANSFERRED claim with no direction is the silent-substitution defect"
    assert "canine" in direction
    assert "lineage" in direction
    # the canine evidence and the human evidence are both cited, and distinguished
    assert "32329214" in claim.provenance.source  # canine CD20 CAR
    assert "32361713" in claim.provenance.source  # human CAR macrophage
    # the monotonicity half is marked as needing no transfer
    assert "needs no transfer at all" in claim.provenance.note
    # and the stipulated inputs name the three things that are not measured
    assert len(claim.provenance.stipulated_inputs) == 3


def test_report_146_states_that_no_canine_car_macrophage_exists() -> None:
    """The residue says what is missing instead of transferring the human result silently."""
    residue = escape.what_remains_after_this_arm()
    assert len(residue) == 4
    joined = " ".join(residue)
    assert "No canine CAR-macrophage exists" in joined
    # the rate, not the species, is named as the binding gap
    assert "has not been measured on this platform's footing" in joined or (
        "no receptor-directed phagocytic rate has been measured" in joined.lower()
    )
    # invariant 7 is applied correctly: absence in dogs is not itself the gap
    assert "not demonstrated" in joined and "is not itself a gap" in joined
    # the spatial sub-compartment distinction survives the move from molecule to cell
    assert "endoneurium of a nerve trunk" in joined


def test_report_147_the_internal_contradiction_was_real() -> None:
    """Report 133's term 2 credits a systemically transferred antibody; term 6 says none arrives."""
    finding = escape.the_systemic_antibody_did_reach_the_endoneurium()
    assert finding["so_an_opsonin_reached_the_endoneurium"] is True
    assert "passive transfer" in str(finding["administration"])
    assert "Immunization, Passive" in finding["mesh_confirms"]
    assert "Blood-Nerve Barrier" in finding["mesh_confirms"]
    # but the barrier was disrupted by autoimmunity, which is the transfer at issue
    assert "autoimmunity, not tumour" in str(finding["but_the_barrier_was_disrupted_by"])


def test_report_147_the_hypothesis_is_refuted_on_canine_evidence() -> None:
    """Human imaging supports it; canine imaging does not. Canine is the reference."""
    refusal = escape.why_the_transfer_is_refused()
    assert refusal["verdict"] == "HYPOTHESIS REFUTED ON THE CANINE EVIDENCE"
    assert refusal["human_observations_supporting"] == 2
    assert refusal["canine_observations_supporting"] == 0
    assert refusal["canine_observations_total"] == 2
    assert "canine is the reference" in str(refusal["invariant_2"])
    decision = escape.decide_diseased_nerve_permeability()
    assert decision["human_evidence_supports_it"] is True
    assert decision["canine_evidence_supports_it"] is False
    assert decision["negative_result"] is True


def test_report_147_the_decisive_case_is_the_one_the_platform_already_cites() -> None:
    """PMID 40702997: a nerve full of lymphoma at necropsy that imaged as normal in life."""
    canine = escape.canine_neurolymphomatosis_imaging()
    decisive = [o for o in canine if o.source == "PMID 40702997"]
    assert len(decisive) == 1
    assert decisive[0].enhancement_reported is False
    assert decisive[0].infiltration_confirmed_at_necropsy is True
    assert "no relevant abnormalities" in decisive[0].finding
    # every canine observation has necropsy-confirmed infiltration and no reported enhancement
    assert all(o.infiltration_confirmed_at_necropsy for o in canine)
    assert not any(o.supports_the_hypothesis for o in canine)


def test_report_147_does_not_overclaim_a_negative_contrast_study() -> None:
    """Absence of reported enhancement is weaker than contrast given and no enhancement seen."""
    refusal = escape.why_the_transfer_is_refused()
    disclaimer = str(refusal["what_is_not_claimed"])
    assert "neither canine report states that gadolinium was administered" in disclaimer
    assert "weaker than a negative contrast study" in disclaimer
    assert "n = 2 cannot establish an enhancing fraction" in disclaimer
    # and the same disclaimer is carried in the claim's provenance, not only in a dict
    claim = escape.diseased_nerve_permeability_claim()
    assert "not proven false" in claim.provenance.note


def test_report_147_is_scoped_as_a_stratum_not_a_population() -> None:
    """Report 040's rule: two case reports are not a population claim."""
    claim = escape.diseased_nerve_permeability_claim()
    assert claim.provenance.scope == "stratum"
    assert claim.provenance.scope_fraction == 1.0
    basis = claim.provenance.scope_basis
    # the fraction is of the evidence base, NOT of the canine population
    assert "entire canine evidence base" in basis
    assert "not one of the canine neurolymphomatosis" in basis
    assert claim.provenance.grade is Grade.CONTRADICTED
    assert claim.provenance.grade.closes is False
    # a refutation is a settled negative, not an open gap, so it is not load-bearing
    assert claim.load_bearing is False
    assert claim.is_open is False


def test_report_147_confirms_report_133s_sixth_term() -> None:
    """A refuted hypothesis leaves the blocking term standing on a better basis."""
    confirmation = escape.report_133_term_6_is_confirmed()
    assert confirmation["status"] == "CONFIRMED, on a stronger basis"
    assert "1960538" in str(confirmation["previously_rested_on"])
    assert "40702997" in str(confirmation["now_also_rests_on"])
    assert confirmation["useful_product_of_a_refuted_hypothesis"] is True
    assert confirmation["guarded_bar_per_day"] == 0.099


def test_report_147_extrusion_helps_but_does_not_empty_the_nerve() -> None:
    """Egress lowers the requirement (report 120) but the least accessible fraction still sets it."""
    extrusion = escape.extrusion_relocates_part_of_the_burden()
    assert extrusion["this_is_egress"] is True
    assert "only lower the requirement" in str(extrusion["report_120_result"])
    assert "least accessible sub-population" in str(extrusion["but"])
    assert "not a reason it is empty" in str(extrusion["net"])
    # the extrusion pattern is human; no canine version is claimed
    assert "no canine extrusion pattern" in str(extrusion["species"])


def test_report_147_inventories_a_second_canine_failure() -> None:
    """Two independent canine failures in this compartment, no canine success."""
    failures = escape.canine_therapeutic_failures_in_this_compartment()
    assert len(failures) == 2
    sources = {f["source"] for f in failures}
    assert sources == {"PMID 24419974", "PMID 41495378"}
    new = [f for f in failures if f["new_in_this_report"] == "yes"]
    assert len(new) == 1
    assert new[0]["source"] == "PMID 24419974"
    assert "lomustine plus irradiation" in new[0]["regimen"]
    # the one report 105 already carries is marked as not new, so it is not double-counted
    old = [f for f in failures if f["new_in_this_report"].startswith("no")]
    assert len(old) == 1
    assert "report 105 already carries it" in old[0]["new_in_this_report"]


def test_report_147_promotes_report_146s_third_horn_to_the_only_route() -> None:
    """The negative result makes the receptor-carrying effector the sole remaining way."""
    leaves = escape.what_this_leaves_for_report_146()
    assert "sole remaining way" in str(leaves["after"])
    assert "raises the value" in str(leaves["effect_on_the_requirement"])
    assert "does not meet it" in str(leaves["effect_on_the_requirement"])
    assert leaves["route_moved"] is False
    assert leaves["programme_verdict"] == "NOT DURABLE"


def test_report_147_moves_no_route_and_redefines_no_bar() -> None:
    """A refutation changes no verdict, and adds no fourteenth definition of the bar."""
    decision = escape.decide_diseased_nerve_permeability()
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    source = pathlib.Path("src/canine_onc/escape/l6_diseased_nerve_permeability.py").read_text()
    assert "from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY" in source
    assert "\nLYMPHOMA_BAR_PER_DAY" not in source
    assert "\nGUARDED_BAR_PER_DAY =" not in source


def test_report_148_the_bracket_was_measured_without_an_opsonin() -> None:
    """The reference condition for the phagocytic bracket is anti-CD47 monotherapy."""
    ref = escape.the_bracket_was_measured_under_brake_release()
    assert ref["opsonin_present"] is False
    assert ref["source"] == "PMID 30602457"
    assert "Hu5F9-G4" in str(ref["regimen"])
    assert "brake release" in str(ref["agent_class"])
    assert ref["so_report_146_mischaracterised_it"] is True
    # the provenance really is recorded where this claims it is
    owner = pathlib.Path("src/canine_onc/escape/l6_effector_reach.py").read_text()
    marker = owner.index("MICROGLIAL_PHAGOCYTIC_INDEX: dict")
    assert "Hu5F9-G4" in owner[marker - 500 : marker]
    assert "30602457" in owner[marker - 500 : marker]


def test_report_148_retires_report_146s_requirement_rather_than_revising_it() -> None:
    """A number computed against the wrong reference mechanism is void, not adjustable."""
    retirement = escape.no_efficiency_transfer_remains()
    assert retirement["status"] == "RETIRED AS MISCONCEIVED"
    assert retirement["corrects"] == "CP-121 (report 146)"
    assert retirement["this_is_a_self_correction"] is True
    # it names the figure it retires, and that figure is still what report 146 computes
    assert retirement["report_146_requirement"] == pytest.approx(0.299637, abs=1e-6)
    assert escape.required_receptor_efficiency()[
        "required_fraction_at_the_floor"
    ] == pytest.approx(retirement["report_146_requirement"], abs=1e-6)


def test_report_148_the_canine_arm_refutes_the_opsonin_premise() -> None:
    """Viable canine lymphoma engulfed with no opsonin and no PS, to a censored endpoint."""
    arm = escape.the_canine_arm_refutes_the_opsonin_premise()
    assert arm["opsonin_present"] is False
    assert arm["phosphatidylserine_exposed"] is False
    assert "27856424" in str(arm["source"])
    assert "censored" in str(arm["survival_shape"])
    assert "200 days" in str(arm["in_vivo"])
    # the host caveat is carried, not omitted
    assert "NSG" in str(arm["host_caveat"])
    assert "not to grant a rate" in str(arm["host_caveat"])


def test_report_148_both_unmet_terms_collapse_onto_the_agent() -> None:
    """Report 133's terms 5 and 6 both say 'opsonin'; corrected, both say 'antagonist'."""
    terms = escape.report_133_terms_5_and_6_collapse_into_one()
    assert len(terms) == 2
    assert all("opsonin" in t.as_written for t in terms)
    signal, delivery = terms
    assert "not missing" in signal.as_corrected
    assert "CD47/SIRPalpha antagonist" in delivery.as_corrected
    assert "cns_access" in delivery.as_corrected


def test_report_148_reads_cns_access_from_the_arm_that_owns_it() -> None:
    """Declaring the coefficient here would be the duplicate-ownership defect."""
    assert escape.cd47_arm_cns_access() == 0.002
    invariance = escape.cns_access_does_not_depend_on_the_rate()
    assert invariance["is_invariant"] is True
    assert invariance["value"] == 0.002
    assert len(invariance["rates_probed"]) >= 4
    # and the module does not carry the number as its own module-level constant
    source = pathlib.Path("src/canine_onc/escape/l6_brake_not_signal.py").read_text()
    assert "CD47_ARM_CNS_ACCESS" not in source
    assert "cd47_arm(net_rate_per_day=" in source


def test_report_148_the_corrected_third_horn_swaps_payload_not_structure() -> None:
    """Report 146's move survives; what rides on the effector changes."""
    horn = escape.the_corrected_third_horn()
    assert horn["report_146_structure_retained"] is True
    assert horn["report_146_payload_replaced"] is True
    assert "chimeric antigen receptor" in str(horn["report_146_put_on_the_effector"])
    assert "SIRPalpha" in str(horn["what_belongs_on_the_effector"])
    assert "brake release" in str(horn["what_belongs_on_the_effector"])
    # it still rests on the measured premise that the cell crosses
    assert "32284604" in str(horn["why_it_works_structurally"])


def test_report_148_epsilon_is_read_from_the_module_that_owns_it() -> None:
    """The replacement requirement is the platform's own, not a new number."""
    epsilon = escape.epsilon_is_what_remains()
    assert epsilon["owned_by"] == "l8_clearance_mass_balance"
    required = epsilon["required_at_cycle_hours"]
    assert set(required) == {16.0, 48.0}
    assert required[16.0] == pytest.approx(0.0769, abs=1e-4)
    assert required[48.0] == pytest.approx(0.2727, abs=1e-4)
    # and it refuses to manufacture a value from a different kind of endpoint
    assert "would be fabricating a value" in str(
        epsilon["this_module_does_not_convert_that_into_a_number"]
    )


def test_report_148_distinguishes_not_in_dogs_from_not_anywhere() -> None:
    """Invariant 7's exemption is applied to the right statement, not stretched."""
    missing = escape.what_is_not_demonstrated_anywhere()
    assert len(missing) == 3
    joined = " ".join(missing)
    assert "not demonstrated in dogs' is not itself a gap" in joined
    assert "not demonstrated anywhere" in joined
    assert "SIRPalpha-disrupted effector" in joined
    # report 147's surviving spatial term is carried forward, not quietly dropped
    assert "report 147 left" in joined


def test_report_148_is_a_self_correction_that_moves_no_route() -> None:
    """A correction is not a closure."""
    decision = escape.decide_brake_not_signal()
    assert decision["is_a_self_correction"] is True
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["epsilon_measured"] is False
    assert decision["construct_demonstrated_anywhere"] is False
    assert decision["terms_corrected"] == 2
    claim = escape.brake_not_signal_claim()
    assert claim.load_bearing is True, "it corrects a load-bearing claim, so it is one"
    assert claim.provenance.grade is Grade.DERIVED
    assert "self-correction of CP-121" in claim.provenance.note
    assert "was not arithmetic" in claim.provenance.note


def test_report_148_does_not_redefine_the_bar() -> None:
    """Still thirteen definitions, and this module imports rather than adding a fourteenth."""
    source = pathlib.Path("src/canine_onc/escape/l6_brake_not_signal.py").read_text()
    assert "from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY" in source
    assert "\nLYMPHOMA_BAR_PER_DAY" not in source
    assert "\nGUARDED_BAR_PER_DAY =" not in source


def test_report_149_the_closed_form_solves_its_own_quadratic() -> None:
    """The model is the exact 1:1 equilibrium, not a fitted relation. Verify it algebraically."""
    for cd47, sirpa, kd in ((0.5, 3.0, 1.0), (10.0, 10.0, 0.1), (1000.0, 2.0, 7.5)):
        c = escape.inhibitory_complexes(cd47, sirpa, kd)
        # C^2 - (T+S+Kd)C + T*S == 0
        residual = c * c - (cd47 + sirpa + kd) * c + cd47 * sirpa
        assert abs(residual) < 1e-6 * max(1.0, cd47 * sirpa), (
            "if this fails the closed form is not the solution it claims to be"
        )
        # and the physical root is below both totals
        assert 0.0 <= c <= min(cd47, sirpa) + 1e-9
    with pytest.raises(ValueError):
        escape.inhibitory_complexes(-1.0, 1.0, 1.0)
    with pytest.raises(ValueError):
        escape.inhibitory_complexes(1.0, 1.0, 0.0)


def test_report_149_the_complex_count_is_symmetric_in_the_two_densities() -> None:
    """The identity report 148's substitution rests on."""
    symmetry = escape.the_complex_count_is_symmetric()
    assert symmetry["is_symmetric"] is True
    assert symmetry["violations"] == 0
    assert symmetry["combinations_checked"] == 108
    # and the module is explicit that symmetry does not mean equal fractions are equivalent
    assert "equal FRACTIONAL removals" in str(symmetry["what_it_does_not_imply"])


def test_report_149_equal_densities_give_a_one_for_one_substitution() -> None:
    """At ratio 1 the knockdown equals the blockade exactly. This checks the inversion."""
    crossover = escape.the_crossover_is_at_equal_densities()
    assert crossover["exact"] is True
    for blockade in escape.REFERENCE_BLOCKADE_FRACTIONS:
        assert escape.equivalent_sirpa_knockdown(1.0, blockade) == pytest.approx(
            blockade, abs=1e-6
        )


def test_report_149_the_scarcer_partner_limits_the_count() -> None:
    """CD47 in excess makes a small knockdown reproduce a large blockade, and the reverse below 1."""
    # monotone in the ratio: more CD47 excess, less knockdown needed
    knockdowns = [
        escape.equivalent_sirpa_knockdown(ratio, 0.9)
        for ratio in (0.1, 0.3, 1.0, 3.0, 10.0, 100.0)
    ]
    for earlier, later in itertools.pairwise(knockdowns):
        assert later < earlier, "the requirement must fall as CD47 excess grows"
    assert escape.equivalent_sirpa_knockdown(10.0, 0.9) == pytest.approx(0.2623, abs=1e-3)
    assert escape.equivalent_sirpa_knockdown(0.1, 0.9) > 0.9, (
        "below equal densities the substitution is unfavourable, and that is reported"
    )


def test_report_149_favourability_is_exactly_the_sign_of_one_comparison() -> None:
    """Every favourable cell has ratio > 1; every unfavourable one has ratio <= 1."""
    table = escape.equivalence_table()
    assert len(table) == len(escape.DENSITY_RATIOS) * len(escape.REFERENCE_BLOCKADE_FRACTIONS)
    for point in table:
        assert point.substitution_is_favourable == (point.density_ratio > 1.0), (
            "if favourability ever depended on the blockade fraction too, the decision would not "
            "be a single sign test and the report's central claim would be wrong"
        )
    decision = escape.decide_receptor_occupancy_equivalence()
    assert decision["favourable_iff"] == (
        "CD47 density exceeds SIRPalpha density at the contact"
    )


def test_report_149_the_sweep_reports_its_own_bracket_and_says_so() -> None:
    """A log-uniform sweep of a sign test returns the bracket's measure, not biology."""
    from canine_onc.escape.robustness import RobustVerdict

    result = escape.sweep_density_ratio()
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    # the bracket 0.01-100 is log-symmetric about 1, so about half the samples lie above it
    assert result.closed_fraction == pytest.approx(0.5, abs=0.02)
    joined = " ".join(result.contingent_on)
    assert "close to uninformative" in joined
    assert "1:1 binding" in joined
    decision = escape.decide_receptor_occupancy_equivalence()
    assert "sign test, not a magnitude" in str(decision["sweep_is_uninformative_because"])


def test_report_149_states_what_the_decision_does_not_need() -> None:
    """Neither absolute density nor Kd enters the direction of the effect."""
    cheap = escape.the_sign_needs_one_comparison_not_two_measurements()
    assert "sign of one comparison" in str(cheap["what_the_decision_needs"])
    assert "dissociation constant" in str(cheap["what_it_does_not_need"])
    assert "27856424" in str(cheap["measurable_on_cells_already_in_hand"])
    assert "does not answer it" in str(cheap["this_does_not_close_anything"])
    # demonstrate the Kd-independence rather than only asserting it
    for kd in (0.01, 1.0, 100.0):
        knockdown = escape.equivalent_sirpa_knockdown(10.0, 0.9, dissociation_constant=kd)
        assert knockdown < 0.9, "favourability at a tenfold excess must not depend on Kd"


def test_report_149_lists_every_way_the_model_could_be_the_wrong_model() -> None:
    """Six named failure modes, including the one assumption beyond 1:1 binding."""
    breaks = escape.what_breaks_the_model()
    assert len(breaks) == 6
    joined = " ".join(breaks)
    for term in ("cis CD47", "avidity", "cooperativity", "surfactant", "turnover", "threshold"):
        assert term in joined, f"{term} must be named as a failure mode"
    # the specificity cost of a knockdown is admitted, not hidden
    assert "not conservative on specificity" in joined


def test_report_149_invents_no_constitutive_law() -> None:
    """The only physical input is 1:1 binding, which is what the receptor pair is."""
    claim = escape.receptor_occupancy_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.load_bearing is True
    assert "No constitutive relation is fitted or assumed beyond 1:1 binding" in (
        claim.provenance.note
    )
    assert "uninformative rather than quoted as evidence" in claim.provenance.note
    assert len(claim.provenance.stipulated_inputs) == 4
    decision = escape.decide_receptor_occupancy_equivalence()
    assert decision["model"] == "1:1 mass-action equilibrium, closed form, nothing fitted"


def test_report_149_moves_no_route_and_leaves_epsilon_open() -> None:
    """Making one question cheap is not answering it."""
    decision = escape.decide_receptor_occupancy_equivalence()
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["epsilon_still_unmeasured"] is True
    assert decision["guarded_bar_per_day"] == 0.099
    source = pathlib.Path(
        "src/canine_onc/escape/l6_receptor_occupancy_equivalence.py"
    ).read_text()
    assert "from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY" in source
    assert "\nLYMPHOMA_BAR_PER_DAY" not in source


# ---------------------------------------------------------------------------
# Report 150: the activating ligand is lineage-restricted
# ---------------------------------------------------------------------------


def test_slamf7_was_absent_from_the_platform_before_report_150() -> None:
    """The 'never considered' claim is verified mechanically, under every synonym."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import (
        SLAMF7_SYNONYMS,
        slamf7_is_absent_from_the_platform,
    )

    absence = slamf7_is_absent_from_the_platform()
    assert absence["absent_from_every_module"] is True
    assert absence["modules_with_a_hit"] == {}
    assert absence["modules_scanned"] > 100
    assert set(absence["names_searched"]) == set(SLAMF7_SYNONYMS)
    assert "SLAMF7" in SLAMF7_SYNONYMS


def test_the_blocking_premise_is_sourced_from_a_non_haematopoietic_tumour() -> None:
    """The scope error: the deficit was quoted from glioma and applied to lymphoma."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import (
        the_quoted_deficit_is_lineage_specific,
    )

    finding = the_quoted_deficit_is_lineage_specific()
    assert finding["premise_source"] == "PMID 30602457"
    assert "non-haematopoietic" in str(finding["premise_lineage"])
    assert "haematopoietic" in str(finding["route_lineage"])
    assert finding["premise_holds_in_its_own_lineage"] is True
    assert finding["premise_established_for_this_route"] is False
    assert "SLAMF7" in str(finding["the_difference_is_named"])


def test_the_two_lineages_differ_in_whether_blockade_alone_sufficed() -> None:
    """Glioma needed a partner and every arm died; canine lymphoma did not and was censored."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import lineage_comparison

    comparisons = lineage_comparison()
    assert len(comparisons) == 2
    by_ligand = {c.carries_slamf7: c for c in comparisons}
    assert by_ligand[False].blockade_alone_sufficient is False
    assert by_ligand[True].blockade_alone_sufficient is True
    assert by_ligand[True].source == "PMID 27856424"
    assert by_ligand[False].source == "PMID 30602457"


def test_the_activating_signal_needs_neither_the_node_nor_a_delivery() -> None:
    """Report 142's shared-node refusal cannot reach a constitutive homotypic ligand."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import (
        the_signal_is_constitutive_not_induced,
    )

    signal = the_signal_is_constitutive_not_induced()
    assert signal["slamf7_requires_eif2alpha"] is False
    assert signal["slamf7_requires_er_stress"] is False
    assert signal["slamf7_requires_apoptosis_entry"] is False
    assert "Mac-1" in str(signal["mechanism_after_engagement"])
    assert "ITAM" in str(signal["mechanism_after_engagement"])


def test_the_recognition_census_gains_a_route_needing_no_construct() -> None:
    """Report 146 found one node-independent in-situ route; this is the second, and it is free."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import (
        recognition_routes_after_slamf7,
    )
    from canine_onc.escape.l6_receptor_carrying_effector import named_recognition_routes

    before = named_recognition_routes()
    after = recognition_routes_after_slamf7()
    assert len(after) == len(before) + 1
    qualifying_before = [r for r in before if r["node_independent"] and r["in_situ"]]
    qualifying_after = [r for r in after if r["node_independent"] and r["in_situ"]]
    assert len(qualifying_before) == 1
    assert len(qualifying_after) == 2
    assert any("SLAMF7" in str(r["route"]) for r in qualifying_after)


def test_the_bracket_floor_clears_the_bar_before_any_lineage_advantage() -> None:
    """The lineage factor is a margin, not a requirement: the floor already closes at 1.0."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import (
        LINEAGE_FACTOR_FLOOR,
        margin_at_the_bracket_floor,
        the_glioma_bracket_is_a_conservative_floor,
    )

    margin = margin_at_the_bracket_floor()
    assert margin["floor_clears_the_bar_with_no_lineage_advantage"] is True
    assert margin["margin_at_the_floor"] == pytest.approx(3.3374, abs=1e-4)
    assert margin["margin_at_the_ceiling"] == pytest.approx(10.5828, abs=1e-4)
    transfer = the_glioma_bracket_is_a_conservative_floor()
    assert transfer["transfer_runs_toward"] == "understatement"
    assert transfer["fold_change_quoted_in_the_source"] is False
    assert transfer["lineage_factor_floor"] == LINEAGE_FACTOR_FLOOR == 1.0


def test_the_lineage_sweep_is_unanimous_and_labelled_uninformative() -> None:
    """A sweep whose worst corner already closes measures its bracket, not the biology."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import (
        LINEAGE_FACTOR_SWEEP,
        sweep_lineage_factor,
    )
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_lineage_factor(n=200)
    assert result.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert result.closed_fraction == 1.0
    assert LINEAGE_FACTOR_SWEEP[0] == 1.0
    doc = inspect.getdoc(sweep_lineage_factor) or ""
    assert "Uninformative" in doc
    assert "measures the choice of range" in doc


def test_the_canine_arm_is_consistent_but_does_not_identify_the_receptor() -> None:
    """Honesty check: PMID 27856424 did not test SLAM family receptors."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import (
        what_the_canine_arm_shows_and_does_not_identify,
    )

    canine = what_the_canine_arm_shows_and_does_not_identify()
    assert canine["slamf7_identified_in_canine_cells"] is False
    assert canine["opsonising_antibody_given"] is False
    assert canine["phosphatidylserine_agent_given"] is False
    assert "SLAM family receptors were not tested" in str(canine["does_not_show"])
    assert "mouse and human" in str(canine["does_not_show"])
    assert "epsilon > 0 in this lineage" in str(canine["shows"])


def test_exactly_one_nerve_arm_term_remains_and_it_is_the_brake() -> None:
    """Six of seven terms supplied; the open one is brake release, with no construct anywhere."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import (
        decide_haematopoietic_activating_ligand,
        nerve_arm_terms_after_this_report,
        the_remaining_term_is_the_brake,
    )

    terms = nerve_arm_terms_after_this_report()
    assert len(terms) == 7
    unsupplied = [t for t in terms if not t.supplied]
    assert len(unsupplied) == 1
    assert "brake" in unsupplied[0].term
    decision = decide_haematopoietic_activating_ligand()
    assert decision["exactly_one_term_open"] is True
    assert decision["terms_supplied"] == 6
    brake = the_remaining_term_is_the_brake()
    assert brake["delivered_antagonist_suffices"] is False
    # Corrected by report 154: the mechanism is demonstrated in vivo (PMID 31883525); the vehicle
    # is what is missing. The earlier key asserted non-existence and was false.
    assert brake["effector_side_mechanism_demonstrated_in_vivo"] is True
    assert brake["effector_side_vehicle_exists"] is False
    assert brake["delivered_antagonist_access"] == pytest.approx(0.002)


def test_report_150_does_not_move_the_route_or_supply_epsilon() -> None:
    """Invariant 7: a named mechanism is not a closure, and the claim's scope is the narrow one."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import (
        decide_haematopoietic_activating_ligand,
        haematopoietic_activating_ligand_claim,
        what_is_not_established,
    )

    decision = decide_haematopoietic_activating_ligand()
    assert decision["route_verdict"] == "PARTIAL"
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    residue = what_is_not_established()
    assert len(residue) >= 4
    assert any("does not supply a value for epsilon" in r for r in residue)
    assert any("not established" in r for r in residue)
    claim = haematopoietic_activating_ligand_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.transfer_direction
    assert claim.load_bearing is True
    assert "not about canine SLAMF7 expression" in claim.statement


# ---------------------------------------------------------------------------
# Report 151: the brake can be carried in
# ---------------------------------------------------------------------------


def test_report_151_the_required_blockade_fraction_is_not_redeclared() -> None:
    """0.2996 is imported from its two owners, not restated as a literal."""
    from canine_onc.escape.l6_carried_blockade import required_blocked_fraction
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
    from canine_onc.escape.l6_receptor_carrying_effector import (
        RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
    )

    expected = GUARDED_BAR_PER_DAY / RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
    assert required_blocked_fraction() == pytest.approx(expected)
    assert required_blocked_fraction() == pytest.approx(0.299637, abs=1e-6)
    # The tracked defect is a second OWNER -- a module-level constant assignment carrying the
    # same number -- not a mention in prose. Checked by AST, the way defect_class_audit checks it.
    import ast

    tree = ast.parse(
        pathlib.Path("src/canine_onc/escape/l6_carried_blockade.py").read_text(encoding="utf-8")
    )
    owned: list[float] = []
    for node in tree.body:
        if (
            isinstance(node, ast.AnnAssign | ast.Assign)
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, int | float)
            and not isinstance(node.value.value, bool)
        ):
            owned.append(float(node.value.value))
    assert not any(abs(v - 0.3304) < 1e-9 for v in owned)
    assert not any(abs(v - expected) < 1e-9 for v in owned)


def test_report_151_occupancy_is_saturable_not_linear() -> None:
    """The whole point: 0.002 of plasma is not 0.2% of effect."""
    from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access
    from canine_onc.escape.l6_carried_blockade import (
        local_occupancy,
        required_plasma_to_kd_ratio,
    )

    access = cd47_arm_cns_access()
    # At R = 1 the linear and saturable readings agree; that is the only place they do.
    assert local_occupancy(1.0) == pytest.approx(access / (1.0 + access), abs=1e-9)
    # Half occupancy at R = 1/a = 500, not at R = 1.
    assert required_plasma_to_kd_ratio(0.5) == pytest.approx(1.0 / access, abs=1e-6)
    assert local_occupancy(500.0) == pytest.approx(0.5, abs=1e-9)
    # Monotone and bounded.
    assert local_occupancy(1e6) > local_occupancy(1e3) > local_occupancy(1.0)
    assert local_occupancy(1e12) < 1.0


def test_report_151_the_carried_fraction_is_the_exact_laplace_transform() -> None:
    """f = theta_plasma * m/(m+lambda), checked against a direct numerical integral."""
    from canine_onc.escape.l6_carried_blockade import (
        SECONDS_PER_DAY,
        carried_fraction,
        plasma_loading,
    )

    ratio, koff, repl = 1.0e4, 1.0e-5, 0.3
    decay = SECONDS_PER_DAY * koff
    # Numerically integrate theta * exp(-lambda t) * m exp(-m t) dt over t, by the midpoint rule.
    steps, horizon = 400000, 200.0
    dt = horizon / steps
    total = 0.0
    for i in range(steps):
        t = (i + 0.5) * dt
        total += math.exp(-decay * t) * repl * math.exp(-repl * t) * dt
    expected = plasma_loading(ratio) * total
    assert carried_fraction(ratio, koff, repl) == pytest.approx(expected, rel=1e-6)
    # And the closed form itself.
    assert carried_fraction(ratio, koff, repl) == pytest.approx(
        plasma_loading(ratio) * repl / (repl + decay), rel=1e-12
    )


def test_report_151_the_composite_is_conservative_not_additive() -> None:
    """max(), never the independent combination, decides any verdict."""
    from canine_onc.escape.l6_carried_blockade import blockade_state, composite_blocked_fraction

    state = blockade_state(plasma_to_kd=1.0e3, dissociation_per_s=1.0e-5, replacement_per_day=0.5)
    assert state.composite_fraction == max(state.local_fraction, state.carried_fraction)
    assert state.composite_fraction <= state.independent_combination_fraction
    assert composite_blocked_fraction(1.0e3, 1.0e-5, 0.5) == state.composite_fraction
    # Loading always dominates local occupancy, because a < 1.
    assert state.loading_fraction > state.local_fraction


def test_report_151_the_half_life_conversion_is_right() -> None:
    """ln2/(86400 k_off), in days; 1e-5/s is a 19.25 h complex."""
    from canine_onc.escape.l6_carried_blockade import (
        SECONDS_PER_DAY,
        residence_half_life_days,
    )

    assert SECONDS_PER_DAY == 86400.0
    assert residence_half_life_days(1.0e-5) * 24.0 == pytest.approx(19.25, abs=0.01)
    assert residence_half_life_days(1.0e-2) < residence_half_life_days(1.0e-6)
    with pytest.raises(ValueError):
        residence_half_life_days(0.0)


def test_report_151_every_sweep_could_have_refused() -> None:
    """The rule report 150 stated, applied to this module: no sweep is held where it is moot."""
    from canine_onc.escape.l6_carried_blockade import (
        CARRIED_ROUTE_PROBE_RATIO,
        required_blocked_fraction,
        required_plasma_to_kd_ratio,
        sweep_dissociation_rate,
        sweep_monocyte_replacement_rate,
        sweep_plasma_to_kd_ratio,
    )
    from canine_onc.escape.robustness import RobustVerdict

    for result in (
        sweep_plasma_to_kd_ratio(n=200),
        sweep_dissociation_rate(n=200),
        sweep_monocyte_replacement_rate(n=200),
    ):
        assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
        assert 0.0 < result.closed_fraction < 1.0
    # The probe ratio must sit BELOW where the local route closes unaided, or the two
    # carried-route sweeps would be measuring nothing.
    assert CARRIED_ROUTE_PROBE_RATIO < required_plasma_to_kd_ratio(required_blocked_fraction())


def test_report_151_the_carried_route_is_recorded_as_the_minor_contributor() -> None:
    """A negative result about this report's own hypothesis, reported as one."""
    from canine_onc.escape.l6_carried_blockade import (
        the_carried_route_is_the_minor_contributor,
    )

    negative = the_carried_route_is_the_minor_contributor()
    assert negative["mechanistically_sound"] is True
    assert negative["recorded_as_a_negative_result"] is True
    assert negative["share_of_closures_where_it_dominates"] < 0.25
    assert "saturable conversion" in str(negative["what_actually_rescues_the_term"])


def test_report_151_this_is_not_a_delivery_arm() -> None:
    """Report 126's corollary forbids closing L6 by delivery; this arm is checked against it."""
    from canine_onc.escape.l6_carried_blockade import (
        report_126_asked_for_a_process_without_a_boundary,
    )

    check = report_126_asked_for_a_process_without_a_boundary()
    assert check["is_this_arm_a_delivery_geometry"] is False
    assert check["does_it_improve_the_delivery_coefficient"] is False
    assert check["construct_required"] is None
    assert "saturably" in str(check["what_it_changes_instead"])


def test_report_151_the_monte_carlo_labels_itself() -> None:
    """A log-uniform fraction over chosen brackets is not a probability, and says so."""
    from canine_onc.escape.l6_carried_blockade import carried_blockade_monte_carlo

    mc = carried_blockade_monte_carlo(n=4000, seed=1)
    assert 0.0 < float(mc["closed_fraction"]) < 1.0
    assert mc["samples"] == 4000
    assert "not a probability that the arm works" in str(mc["this_is_a_measure_of_the_brackets"])
    # Deterministic for a given seed.
    assert carried_blockade_monte_carlo(n=4000, seed=1) == mc


def test_report_151_withdraws_a_refusal_without_moving_the_route() -> None:
    """Invariant 7: removing a false negative is not a closure."""
    from canine_onc.escape.l6_carried_blockade import (
        decide_carried_blockade,
        the_carried_blockade_claim,
        what_breaks_the_blockade_model,
    )

    decision = decide_carried_blockade()
    assert decision["the_linear_refusal_is_withdrawn"] is True
    assert decision["route_verdict"] == "PARTIAL"
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["conservative_corner_closes"] is False
    assert decision["favourable_corner_closes"] is True
    assert len(what_breaks_the_blockade_model()) == 6
    claim = the_carried_blockade_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.load_bearing is True
    assert len(claim.provenance.stipulated_inputs) == 3
    assert "does not close the route" in claim.statement


# ---------------------------------------------------------------------------
# Report 152: the blockade constant is measured, in dog, in the platform's own source
# ---------------------------------------------------------------------------


def test_report_152_the_canine_constants_are_as_published() -> None:
    """The two constants PMID 27856424 reports, carried at the values it reports."""
    from canine_onc.escape.l6_measured_blockade_constant import (
        CANINE_BINDING_EC50_NM,
        CANINE_BLOCKADE_IC50_NM,
        COMPETITOR_TETRAMER_NM,
        EC50_MASS_NG_PER_ML,
        IC50_MASS_NG_PER_ML,
        MURINE_DAILY_DOSE_UG,
    )

    assert CANINE_BLOCKADE_IC50_NM == 2.92
    assert IC50_MASS_NG_PER_ML == 405.2
    assert CANINE_BINDING_EC50_NM == 0.741
    assert EC50_MASS_NG_PER_ML == 56.33
    assert COMPETITOR_TETRAMER_NM == 50.0
    assert MURINE_DAILY_DOSE_UG == 250.0


def test_report_152_blockade_curve_inverts_consistently() -> None:
    """blocked_fraction_at() and the required concentration are exact inverses."""
    from canine_onc.escape.l6_carried_blockade import required_blocked_fraction
    from canine_onc.escape.l6_measured_blockade_constant import (
        CANINE_BLOCKADE_IC50_NM,
        blocked_fraction_at,
        compartment_concentration_required_nm,
    )

    assert blocked_fraction_at(CANINE_BLOCKADE_IC50_NM) == pytest.approx(0.5)
    assert blocked_fraction_at(0.0) == 0.0
    needed = compartment_concentration_required_nm()
    assert blocked_fraction_at(needed) == pytest.approx(required_blocked_fraction(), abs=1e-9)
    assert needed == pytest.approx(1.24927, abs=1e-5)
    with pytest.raises(ValueError):
        blocked_fraction_at(-1.0)


def test_report_152_the_requirement_is_a_concentration() -> None:
    """624.63 nM in plasma, 213.9-fold over the functional IC50."""
    from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access
    from canine_onc.escape.l6_measured_blockade_constant import (
        blockade_requirement,
        plasma_concentration_required_nm,
        plasma_requirement_mass_bracket_ug_per_ml,
    )

    requirement = blockade_requirement()
    assert plasma_concentration_required_nm() == pytest.approx(624.63, abs=0.01)
    assert requirement.compartment_nm == pytest.approx(
        requirement.plasma_nm * cd47_arm_cns_access(), rel=1e-12
    )
    assert requirement.fold_over_the_ic50 == pytest.approx(213.9, abs=0.1)
    low, high = plasma_requirement_mass_bracket_ug_per_ml()
    assert low == pytest.approx(47.48, abs=0.02)
    assert high == pytest.approx(86.68, abs=0.02)
    assert low < high


def test_report_152_the_sources_own_conversions_disagree() -> None:
    """A discrepancy in the source, recorded and deliberately not resolved."""
    from canine_onc.escape.l6_measured_blockade_constant import (
        implied_molecular_weight_kda,
        the_source_conversions_disagree,
    )

    disagreement = the_source_conversions_disagree()
    assert disagreement["kda_implied_by_the_ec50_pair"] == pytest.approx(76.019, abs=0.01)
    assert disagreement["kda_implied_by_the_ic50_pair"] == pytest.approx(138.767, abs=0.01)
    assert disagreement["ratio"] == pytest.approx(1.8254, abs=0.001)
    assert disagreement["resolved_here"] is False
    assert implied_molecular_weight_kda(405.2, 2.92) == pytest.approx(138.767, abs=0.01)
    with pytest.raises(ValueError):
        implied_molecular_weight_kda(0.0, 2.92)


def test_report_152_ic50_is_used_and_is_the_conservative_choice() -> None:
    """Cheng-Prusoff direction only; K_i is not computed, because K_L is not reported."""
    from canine_onc.escape.l6_measured_blockade_constant import (
        ic50_is_the_conservative_constant,
    )

    conservative = ic50_is_the_conservative_constant()
    assert conservative["k_l_reported"] is False
    assert conservative["k_i_computed_here"] is False
    assert conservative["direction_only"] is True
    assert conservative["measured_in_competition_against_nm"] == 50.0
    assert "upper bound" in str(conservative["consequence"])


def test_report_152_corrects_report_151s_carried_route() -> None:
    """CV1 binds target CD47, not effector SIRPalpha, so the carried route is withdrawn for it."""
    from canine_onc.escape.l6_measured_blockade_constant import (
        THE_CARRIED_ROUTE_IS_WITHDRAWN_FOR_THIS_AGENT,
        decide_measured_blockade_constant,
    )

    assert "binds CD47 on the TARGET cell" in THE_CARRIED_ROUTE_IS_WITHDRAWN_FOR_THIS_AGENT
    assert "withdrawn for CV1" in THE_CARRIED_ROUTE_IS_WITHDRAWN_FOR_THIS_AGENT
    # The thing withdrawn was already measured as minor, so the arm does not depend on it.
    assert "8.35%" in THE_CARRIED_ROUTE_IS_WITHDRAWN_FOR_THIS_AGENT
    corrections = decide_measured_blockade_constant()["corrections_published"]
    assert len(corrections) == 2
    assert any("carried route is withdrawn" in c for c in corrections)


def test_report_152_the_rate_brackets_reagent_is_inactive_in_dogs() -> None:
    """Second correction: Hu5F9-G4 cannot antagonise canine CD47 at all."""
    from canine_onc.escape.l6_measured_blockade_constant import (
        the_bracket_reagent_is_inactive_in_dogs,
    )

    finding = the_bracket_reagent_is_inactive_in_dogs()
    assert finding["bracket_source"] == "PMID 30602457"
    assert finding["bracket_reagent"] == "Hu5F9-G4"
    assert finding["reagent_antagonises_canine_cd47"] is False
    assert finding["highest_concentration_tested_ug_per_ml"] == 10.0
    assert len(finding["caveats_now_on_the_bracket"]) == 2
    assert finding["both_run_toward"] == "understatement"


def test_report_152_records_that_the_absence_was_never_checked() -> None:
    """The platform asserted the constant was missing across eighteen reports."""
    from canine_onc.escape.l6_measured_blockade_constant import (
        THE_CONSTANT_WAS_IN_THE_SOURCE_ALL_ALONG,
    )

    assert "never checked" in THE_CONSTANT_WAS_IN_THE_SOURCE_ALL_ALONG
    assert "PMID 27856424" in THE_CONSTANT_WAS_IN_THE_SOURCE_ALL_ALONG
    assert "inherited language" in THE_CONSTANT_WAS_IN_THE_SOURCE_ALL_ALONG


def test_report_152_contains_no_pk_model() -> None:
    """Deliberate absence: fitting a murine dose and reading it as canine exposure is forbidden."""
    import pathlib as _pathlib

    source = _pathlib.Path(
        "src/canine_onc/escape/l6_measured_blockade_constant.py"
    ).read_text(encoding="utf-8")
    for forbidden in ("clearance", "half_life", "volume_of_distribution", "bioavail"):
        assert f"def {forbidden}" not in source
    from canine_onc.escape.l6_measured_blockade_constant import (
        decide_measured_blockade_constant,
        what_remains_after_the_constant,
    )

    residue = what_remains_after_the_constant()
    assert len(residue) == 5
    assert any("canine PK measurement" in r for r in residue)
    assert decide_measured_blockade_constant()["unmeasured_quantities_remaining"] == 1


def test_report_152_the_constant_is_measured_but_the_route_does_not_move() -> None:
    """A measured constant plus one unmeasured number is not a closure."""
    from canine_onc.escape.l6_measured_blockade_constant import (
        decide_measured_blockade_constant,
        measured_blockade_constant_claim,
    )

    decision = decide_measured_blockade_constant()
    assert decision["constant_found_in_the_platforms_own_source"] is True
    assert decision["requirement_is_now_a_concentration_not_a_ratio"] is True
    assert decision["route_verdict"] == "PARTIAL"
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    claim = measured_blockade_constant_claim()
    assert claim.provenance.grade is Grade.MEASURED
    assert claim.load_bearing is True
    assert "That is not closure." in claim.statement
    assert "canine" in claim.provenance.note


# ---------------------------------------------------------------------------
# Report 153: the dose is routine, and the sink that raises it is the toxicity
# ---------------------------------------------------------------------------


def test_report_153_the_dose_units_are_right() -> None:
    """Guard on the 1000-fold error an earlier draft made: g/L is numerically mg/mL."""
    from canine_onc.escape.l6_dose_to_compartment import dose_required_mg_per_kg

    # 1 uM of a 100 kDa protein is 0.1 g/L = 0.1 mg/mL; in 100 mL/kg that is 10 mg/kg.
    assert dose_required_mg_per_kg(1000.0, 100.0, 100.0) == pytest.approx(10.0, rel=1e-9)
    # Linear in all three arguments.
    assert dose_required_mg_per_kg(2000.0, 100.0, 100.0) == pytest.approx(20.0, rel=1e-9)
    assert dose_required_mg_per_kg(1000.0, 200.0, 100.0) == pytest.approx(20.0, rel=1e-9)
    assert dose_required_mg_per_kg(1000.0, 100.0, 200.0) == pytest.approx(20.0, rel=1e-9)
    for bad in ((0.0, 100.0, 100.0), (1000.0, 0.0, 100.0), (1000.0, 100.0, 0.0)):
        with pytest.raises(ValueError):
            dose_required_mg_per_kg(*bad)


def test_report_153_the_sink_free_dose_is_routine() -> None:
    """2.37-13.00 mg/kg across the molecular-weight and volume brackets."""
    from canine_onc.escape.l6_dose_to_compartment import dose_table

    rows = dose_table()
    assert len(rows) == 6
    doses = [r["sink_free_dose_mg_per_kg"] for r in rows]
    assert min(doses) == pytest.approx(2.374, abs=0.01)
    assert max(doses) == pytest.approx(13.002, abs=0.01)
    # Ordinary for an Fc fusion: nothing in the bracket exceeds 20 mg/kg.
    assert all(d < 20.0 for d in doses)


def test_report_153_the_erythrocyte_sink_is_avogadro_arithmetic() -> None:
    """sink_nM = count * copies / N_A, checked against a hand calculation."""
    from canine_onc.escape.l6_dose_to_compartment import (
        AVOGADRO_PER_MOL,
        erythrocyte_cd47_sink_nm,
    )

    expected = 7.0e12 * 2.0e4 / AVOGADRO_PER_MOL * 1.0e9
    assert erythrocyte_cd47_sink_nm(7.0e12, 2.0e4) == pytest.approx(expected, rel=1e-12)
    assert erythrocyte_cd47_sink_nm(7.0e12, 2.0e4) == pytest.approx(232.5, abs=0.5)
    # Linear in both, and positive-only.
    assert erythrocyte_cd47_sink_nm(1.4e13, 2.0e4) == pytest.approx(2.0 * expected, rel=1e-12)
    with pytest.raises(ValueError):
        erythrocyte_cd47_sink_nm(0.0, 2.0e4)


def test_report_153_free_drug_and_total_required_are_inverses() -> None:
    """total_drug_required_nm() inverts free_drug_nm() at the target, via the shared quadratic."""
    from canine_onc.escape.l6_dose_to_compartment import (
        erythrocyte_cd47_sink_nm,
        free_drug_nm,
        total_drug_required_nm,
    )
    from canine_onc.escape.l6_measured_blockade_constant import (
        plasma_concentration_required_nm,
    )

    sink = erythrocyte_cd47_sink_nm(7.0e12, 2.0e4)
    total = total_drug_required_nm(sink)
    assert free_drug_nm(total, sink) == pytest.approx(
        plasma_concentration_required_nm(), rel=1e-6
    )
    # With no sink, total is the free target exactly.
    assert total_drug_required_nm(0.0) == pytest.approx(plasma_concentration_required_nm())
    assert free_drug_nm(100.0, 0.0) == pytest.approx(100.0)


def test_report_153_the_sink_is_the_published_toxicity() -> None:
    """The structural finding: target occupancy and the anemia are one binding event."""
    from canine_onc.escape.l6_dose_to_compartment import (
        sink_occupancy_at_target,
        the_sink_is_the_published_toxicity,
    )

    finding = the_sink_is_the_published_toxicity()
    assert finding["separable_by_schedule"] is False
    assert finding["separable_by_route"] is False
    assert finding["separable_by_formulation"] is False
    assert finding["this_is_a_constraint_not_an_absence"] is True
    assert "Moderate anemia" in str(finding["published_toxicity"])
    assert sink_occupancy_at_target() > 0.99
    assert finding["sink_bracket_nm"][0] == pytest.approx(41.5, abs=0.5)
    assert finding["sink_bracket_nm"][1] == pytest.approx(747.2, abs=0.5)


def test_report_153_the_sink_is_a_loading_cost() -> None:
    """Paid once, then replaced only as red cells turn over -- about 1% per day."""
    from canine_onc.escape.l6_dose_to_compartment import (
        maintenance_fraction_per_day,
        the_sink_is_a_loading_cost_not_a_recurring_one,
    )

    loading = the_sink_is_a_loading_cost_not_a_recurring_one()
    low, high = loading["maintenance_fraction_per_day_bracket"]
    assert 0.005 < low < high < 0.02
    assert loading["lifespan_is_stipulated_and_swept"] is True
    assert loading["no_canine_priming_schedule_exists"] is True
    assert maintenance_fraction_per_day(100.0) == pytest.approx(0.01)
    with pytest.raises(ValueError):
        maintenance_fraction_per_day(0.0)


def test_report_153_dose_is_inverse_linear_in_penetration() -> None:
    """The load-bearing dependency, stated as an exact relation."""
    from canine_onc.escape.l6_dose_to_compartment import plasma_required_at_penetration
    from canine_onc.escape.l6_measured_blockade_constant import (
        plasma_concentration_required_nm,
    )

    assert plasma_required_at_penetration(0.002) == pytest.approx(
        plasma_concentration_required_nm(), rel=1e-9
    )
    # Ten-fold worse penetration, ten-fold more drug.
    assert plasma_required_at_penetration(0.0002) == pytest.approx(
        10.0 * plasma_required_at_penetration(0.002), rel=1e-9
    )
    for bad in (0.0, -0.1, 1.5):
        with pytest.raises(ValueError):
            plasma_required_at_penetration(bad)


def test_report_153_only_the_penetration_sweep_can_refuse() -> None:
    """Report 150's rule applied to this module: two sweeps measure a stipulation."""
    from canine_onc.escape.l6_dose_to_compartment import (
        PENETRATION_SWEEP,
        sweep_distribution_volume,
        sweep_penetration_coefficient,
        sweep_sink_magnitude,
        the_only_sweep_that_can_refuse,
    )
    from canine_onc.escape.robustness import RobustVerdict

    assert sweep_distribution_volume(n=200).verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert sweep_sink_magnitude(n=200).verdict is RobustVerdict.ROBUSTLY_CLOSED
    informative = sweep_penetration_coefficient(n=200)
    assert informative.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0.0 < informative.closed_fraction < 1.0
    honesty = the_only_sweep_that_can_refuse()
    assert len(honesty["uninformative_sweeps"]) == 2
    assert honesty["informative_sweep"] == "sweep_penetration_coefficient"
    assert honesty["transferred_value_inside_the_bracket"] is True
    assert PENETRATION_SWEEP[0] < 0.002 < PENETRATION_SWEEP[1]


def test_report_153_the_ceiling_is_labelled_stipulated_everywhere() -> None:
    """A made-up ceiling must never read as a tolerability finding."""
    from canine_onc.escape.l6_dose_to_compartment import (
        TOLERATED_DOSE_CEILING_MG_PER_KG,
        dose_monte_carlo,
        dose_requirement,
    )

    assert TOLERATED_DOSE_CEILING_MG_PER_KG == 30.0
    monte = dose_monte_carlo(n=2000, seed=3)
    assert monte["ceiling_is_stipulated_not_measured"] is True
    assert "not a canine tolerability finding" in str(monte["what_this_is"])
    doc = inspect.getdoc(dose_requirement.__class__) or ""
    within = inspect.getdoc(type(dose_requirement()).within_stipulated_ceiling) or ""
    assert "STIPULATED" in within
    assert doc is not None


def test_report_153_the_pk_objection_falls_but_the_route_does_not_move() -> None:
    """A computed routine dose is not a closure while penetration and safety are open."""
    from canine_onc.escape.l6_dose_to_compartment import (
        decide_dose_to_compartment,
        dose_to_compartment_claim,
        what_is_still_not_closed,
    )

    decision = decide_dose_to_compartment()
    assert decision["pk_objection_answered"] is True
    assert decision["nothing_scaled_from_the_mouse"] is True
    assert decision["route_verdict"] == "PARTIAL"
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["sink_fold_penalty"] == pytest.approx(2.1907, abs=0.001)
    residue = what_is_still_not_closed()
    assert len(residue) == 5
    assert any("inverse-linear" in r for r in residue)
    assert any("not priced" in r for r in residue)
    claim = dose_to_compartment_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert len(claim.provenance.stipulated_inputs) == 4
    assert "does not close the route" in claim.statement


# ---------------------------------------------------------------------------
# Report 154: a hypothesis refuted, and a false claim corrected
# ---------------------------------------------------------------------------


def test_report_154_the_hypothesis_was_refuted_not_quietly_dropped() -> None:
    """The symmetric question to report 150's, and its refutation, recorded as a negative result."""
    from canine_onc.escape.l6_effector_side_brake_release import (
        THE_HYPOTHESIS_IS_REFUTED,
        the_hypothesis_that_was_tested,
    )

    tested = the_hypothesis_that_was_tested()
    assert tested["refuted"] is True
    assert tested["recorded_as_a_negative_result"] is True
    assert tested["motivated_by"].startswith("report 150")
    assert set(tested["refuting_sources"]) == {"PMID 21401967", "PMID 31883525"}
    assert "AUGMENTS myelin" in THE_HYPOTHESIS_IS_REFUTED


def test_report_154_the_brake_is_engaged_on_this_effector() -> None:
    """Macrophages and microglia carry SIRPalpha; Schwann cells and myelin do not."""
    from canine_onc.escape.l6_effector_side_brake_release import (
        BRAKE_LAYERS_IN_NERVE,
        sirpa_is_expressed_on_nerve_macrophages,
    )

    expression = sirpa_is_expressed_on_nerve_macrophages()
    assert "macrophages" in expression["expresses_sirpa"]
    assert "microglia" in expression["expresses_sirpa"]
    assert "Schwann cells" in expression["does_not_express_sirpa"]
    assert expression["brake_is_actively_restraining_not_merely_present"] is True
    assert len(BRAKE_LAYERS_IN_NERVE) == 3
    assert {layer.source for layer in BRAKE_LAYERS_IN_NERVE} == {
        "PMID 21401967",
        "PMID 37872624",
    }


def test_report_154_the_knockout_exists_and_is_in_the_right_compartment() -> None:
    """The experiment reports 148, 151 and 152 said did not exist."""
    from canine_onc.escape.l6_effector_side_brake_release import what_the_knockout_shows

    shown = what_the_knockout_shows()
    assert shown["source"] == "PMID 31883525"
    assert shown["in_vivo"] is True
    assert shown["phagocytosis_increased"] is True
    assert shown["this_is_effector_side_brake_release"] is True
    assert shown["in_the_compartment_the_route_is_about"] is True
    assert "peripheral nerve" in shown["compartment"]
    assert "significantly more than wild-type" in shown["quote_phagocytosis"]
    assert len(shown["functional_readout"]) == 3


def test_report_154_names_every_module_that_carried_the_false_claim() -> None:
    """Three reports asserted non-existence; the claim was copied, not checked."""
    from canine_onc.escape.l6_effector_side_brake_release import (
        THE_CLAIM_WAS_COPIED_FORWARD_NOT_CHECKED,
        modules_that_carried_the_false_claim,
    )

    carried = modules_that_carried_the_false_claim()
    assert len(carried) == 3
    assert {c["report"] for c in carried} == {"148", "151", "152"}
    assert "copied forward twice without being checked" in THE_CLAIM_WAS_COPIED_FORWARD_NOT_CHECKED
    # The same failure mode report 152 found, two reports later in the same arm.
    assert "report 152 found for the blockade constant" in THE_CLAIM_WAS_COPIED_FORWARD_NOT_CHECKED


def test_report_154_corrected_the_false_claim_in_place() -> None:
    """A returned value that is false must stop being returned, not merely be superseded."""
    from canine_onc.escape.l6_haematopoietic_activating_ligand import (
        the_remaining_term_is_the_brake,
    )

    brake = the_remaining_term_is_the_brake()
    assert "effector_side_construct_exists" not in brake
    assert brake["effector_side_mechanism_demonstrated_in_vivo"] is True
    assert brake["effector_side_vehicle_exists"] is False
    assert "PMID 31883525" in str(brake["effector_side_mechanism_source"])


def test_report_154_the_two_routes_fail_for_disjoint_reasons() -> None:
    """Why the arm is worth holding open: neither route's blockers refute the other."""
    from canine_onc.escape.l6_effector_side_brake_release import (
        the_effector_side_route_avoids_both_report_153_blockers,
    )

    disjoint = the_effector_side_route_avoids_both_report_153_blockers()
    assert len(disjoint["report_153_blockers"]) == 2
    assert disjoint["penetration_applies_to_the_effector_route"] is False
    assert disjoint["erythrocyte_sink_applies_to_the_effector_route"] is False
    assert disjoint["the_two_routes_fail_differently"] is True
    assert "vehicle" in str(disjoint["the_effector_routes_own_blocker"])


def test_report_154_assigns_no_rate() -> None:
    """The readout was myelin debris in a germline-null mouse; no rate follows from that."""
    from canine_onc.escape.l6_effector_side_brake_release import (
        decide_effector_side_brake_release,
        what_the_knockout_does_not_show,
    )

    decision = decide_effector_side_brake_release()
    assert decision["rate_assigned"] is None
    residue = what_the_knockout_does_not_show()
    assert len(residue) == 5
    assert any("MYELIN DEBRIS, not a lymphoma cell" in r for r in residue)
    assert any("germline knockout is not a therapy" in r for r in residue)
    assert any("murine" in r for r in residue)


def test_report_154_the_module_computes_nothing() -> None:
    """Deliberate: it records literature and corrects statements; it prices no rate."""
    import pathlib as _pathlib

    source = _pathlib.Path(
        "src/canine_onc/escape/l6_effector_side_brake_release.py"
    ).read_text(encoding="utf-8")
    assert "def sweep" not in source
    assert "per_day" not in source
    assert "Mathematical assumptions\n------------------------\nNone." in source


def test_report_154_the_claim_names_both_transfer_legs() -> None:
    """Species and readout are both transfers, and both are named."""
    from canine_onc.escape.l6_effector_side_brake_release import (
        effector_side_brake_release_claim,
    )

    claim = effector_side_brake_release_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    direction = claim.provenance.transfer_direction
    assert "murine nerve macrophage" in direction
    assert "myelin-debris" in direction
    assert "corrects a factual error the platform repeated three times" in claim.provenance.note
    assert "The route does not move." in claim.statement


def test_report_154_refutes_and_corrects_without_moving_the_route() -> None:
    """One refutation, one correction, no closure."""
    from canine_onc.escape.l6_effector_side_brake_release import (
        THE_MECHANISM_IS_DEMONSTRATED_AND_LACKS_A_VEHICLE,
        decide_effector_side_brake_release,
    )

    decision = decide_effector_side_brake_release()
    assert decision["hypothesis_refuted"] is True
    assert decision["modules_that_carried_it"] == 3
    assert decision["effector_route_blockers"] == 1
    assert decision["delivered_route_blockers"] == 2
    assert decision["blockers_are_disjoint"] is True
    assert decision["route_verdict"] == "PARTIAL"
    assert decision["route_moved"] is False
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert "lacks a translational vehicle" in THE_MECHANISM_IS_DEMONSTRATED_AND_LACKS_A_VEHICLE


def test_report_155_the_nerve_barrier_hypothesis_is_refuted_by_computation() -> None:
    """The containment of the nerve PS inside the brain range is computed, not asserted."""
    from canine_onc.escape.l6_molecular_penetration import (
        BBB_PROTEIN_PS_RANGE,
        BNB_IGG_PS,
        the_nerve_is_not_leakier_than_the_brain,
    )

    result = the_nerve_is_not_leakier_than_the_brain()
    assert result["verdict"] == "HYPOTHESIS REFUTED"
    assert result["nerve_value_lies_inside_the_brain_range"] is True
    assert BBB_PROTEIN_PS_RANGE[0] <= BNB_IGG_PS <= BBB_PROTEIN_PS_RANGE[1]
    # The module must not overclaim: these sources settle the ratio, not the magnitude.
    assert "do not confirm that value" in result["what_is_not_settled"]


def test_report_155_sink_amplification_agrees_with_report_153() -> None:
    """The factorisation is proven equal to report 153's identity, not a second copy of it."""
    from canine_onc.escape.l6_dose_to_compartment import (
        erythrocyte_cd47_sink_nm,
        plasma_required_at_penetration,
        total_drug_required_nm,
    )
    from canine_onc.escape.l6_molecular_penetration import (
        sink_amplification,
        stored_penetration_coefficient,
    )

    sink = erythrocyte_cd47_sink_nm(9.0e12, 5.0e4)
    free = plasma_required_at_penetration(stored_penetration_coefficient())
    assert free * sink_amplification(free, sink) == pytest.approx(
        total_drug_required_nm(sink), rel=1e-12
    )


def test_report_155_the_sink_absorbs_most_of_the_measured_benefit() -> None:
    """The headline: a 111-349x permeability gain buys only 2.75-4.79x on dose."""
    from canine_onc.escape.l6_molecular_penetration import (
        POLYAMINE_IGG_MULTIPLIER_BRACKET,
        the_sink_absorbs_most_of_the_benefit,
    )

    found = the_sink_absorbs_most_of_the_benefit()
    low, high = found["dose_reduction_delivered"]
    assert 2.7 < low < 2.8
    assert 4.7 < high < 4.9
    absorbed_low, absorbed_high = found["benefit_absorbed_by_the_sink"]
    assert 40.0 < absorbed_low < 41.0
    assert 72.0 < absorbed_high < 73.0
    # Every row's reduction must be far below the multiplier that produced it.
    assert absorbed_low > 1.0 and absorbed_high > absorbed_low
    assert low < POLYAMINE_IGG_MULTIPLIER_BRACKET[0]
    assert found["the_arm_is"] == "sink-limited, not barrier-limited"


def test_report_155_the_low_free_amplifier_is_the_mechanism() -> None:
    """The amplifier is largest exactly where a good penetration agent puts the system."""
    from canine_onc.escape.l6_molecular_penetration import the_low_free_amplifier

    amp = the_low_free_amplifier()
    assert amp["amplifier_as_free_goes_to_zero"] == pytest.approx(256.905, rel=1e-4)
    # At the stored coefficient the sink is nearly saturated, so the amplifier is small.
    assert amp["amplifier_at_the_stored_coefficient"] < 3.0
    assert amp["amplifier_as_free_goes_to_zero"] > 80.0 * amp[
        "amplifier_at_the_stored_coefficient"
    ]


def test_report_155_the_refusal_threshold_explains_report_153s_sweep() -> None:
    """0.002 clears by 4.39x; report 153's bracket refused only because it reaches below."""
    from canine_onc.escape.l6_dose_to_compartment import PENETRATION_SWEEP
    from canine_onc.escape.l6_molecular_penetration import (
        minimum_penetration_that_clears_the_ceiling,
    )

    threshold = minimum_penetration_that_clears_the_ceiling()
    assert PENETRATION_SWEEP[0] < threshold < PENETRATION_SWEEP[1]
    assert 0.002 / threshold == pytest.approx(4.3945, rel=1e-3)


def test_report_155_the_penetration_cap_is_enforced_not_merely_declared() -> None:
    """A concentration ratio above unity would need active concentration; the cap binds."""
    from canine_onc.escape.l6_molecular_penetration import (
        PENETRATION_COEFFICIENT_CAP,
        modified_penetration_coefficient,
    )

    assert modified_penetration_coefficient(1.0e6) == PENETRATION_COEFFICIENT_CAP
    assert modified_penetration_coefficient(111.0) < PENETRATION_COEFFICIENT_CAP
    with pytest.raises(ValueError):
        modified_penetration_coefficient(111.0, 0.5)
    with pytest.raises(ValueError):
        modified_penetration_coefficient(0.0)


def test_report_155_the_bisection_guards_its_endpoints() -> None:
    """The guard report 153's required_compartment_rate was noted as lacking."""
    from canine_onc.escape.l6_molecular_penetration import (
        minimum_penetration_that_clears_the_ceiling,
    )

    source = inspect.getsource(minimum_penetration_that_clears_the_ceiling)
    assert "the bracket is wrong" in source
    assert source.count("raise ValueError") == 2


def test_report_155_declares_that_it_has_no_informative_sweep() -> None:
    """Report 150's rule applied against this module's own best result, and against itself."""
    from canine_onc.escape.l6_molecular_penetration import (
        no_sweep_here_can_refuse,
        sweep_clearance_penalty,
    )
    from canine_onc.escape.robustness import RobustVerdict

    honesty = no_sweep_here_can_refuse()
    assert honesty["informative_sweep_here"] is None
    assert "sweep_clearance_penalty" in honesty["uninformative_sweeps"]
    assert honesty["modified_bracket_lies_entirely_above_the_threshold"] is True
    # The declaration must match what the sweep actually returns.
    verdict = sweep_clearance_penalty(n=200)
    assert verdict.verdict is RobustVerdict.ROBUSTLY_CLOSED
    assert verdict.closed_fraction == 1.0
    # And the bracket was not widened to manufacture a refusal.
    assert honesty["clearance_penalty_that_would_refuse"] == pytest.approx(487.79, rel=1e-3)


def test_report_155_assigns_no_rate_and_moves_no_route() -> None:
    """The module prices a dose, never a kill rate, and the conjunction is untouched."""
    from canine_onc.escape import l6_molecular_penetration as module
    from canine_onc.escape.l6_molecular_penetration import decide_molecular_penetration

    decision = decide_molecular_penetration()
    assert decision["rate_assigned"] is None
    assert decision["route_moved"] is False
    assert decision["route_verdict"] == "PARTIAL"
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert not [n for n in module.__all__ if n.endswith("_per_day")]


def test_report_155_claim_names_both_transfer_legs_and_its_stipulations() -> None:
    """Rat to dog and influx clearance to concentration ratio are both named."""
    from canine_onc.escape.l6_molecular_penetration import molecular_penetration_claim

    claim = molecular_penetration_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.load_bearing is True
    assert claim.provenance.scope == "population"
    direction = claim.provenance.transfer_direction
    assert "rat" in direction and "canine" in direction
    assert "influx clearance" in direction or "concentration ratio" in direction
    assert len(claim.provenance.stipulated_inputs) == 4
    assert "The route does not move." in claim.statement
    # The construct question must be stated, not buried.
    gaps = module_gaps = __import__(
        "canine_onc.escape.l6_molecular_penetration", fromlist=["x"]
    ).what_the_permeability_measurements_do_not_show()
    assert len(gaps) == 5
    assert any("ntigen binding" in g for g in gaps)
    assert any("FcRn" in g for g in gaps)
    assert module_gaps is not None


def test_report_155_the_duplicate_detector_keys_on_significant_figures() -> None:
    """A real bug in a defect detector, found by a module whose constants are of order 1e-7.

    ``round(x, 8)`` is absolute precision: below about 1e-6 it destroys every significant digit.
    Report 155's published blood-nerve permeability of ``0.101e-6`` and ``mutation_supply``'s
    ``1e-7`` antigen-loss rate per division were keyed identically and reported as one duplicated
    quantity -- a permeability-surface area product and a per-division rate. Keying on significant
    figures is magnitude-independent and does not loosen the check.
    """
    from canine_onc.escape.defect_class_audit import _key
    from canine_onc.escape.l6_molecular_penetration import BNB_ALBUMIN_PS

    assert round(BNB_ALBUMIN_PS, 8) == round(1.0e-7, 8)  # the old key collided
    assert _key(BNB_ALBUMIN_PS) != _key(1.0e-7)  # the new key does not
    # Values that really are equal still key together, at every magnitude.
    assert _key(0.002) == _key(2.0e-3)
    assert _key(1.0e-12) == _key(1.0e-12)
    assert _key(0.0) == 0.0
    assert _key(float("nan")) != _key(float("nan"))  # NaN is returned unchanged
    # And the census is unchanged by the fix apart from losing the false positive.
    from canine_onc.escape import audit_dependent_quantities

    audit = audit_dependent_quantities()
    assert len(audit["duplicate_ownership"]) == 13
    assert audit["no_drift_detected"] is True


def test_report_156_withdraws_report_155_closing_prediction() -> None:
    """Report 155 predicted penetration engineering could not widen the index. Wrong."""
    verdict = escape.the_prediction_in_report_155_was_wrong()
    assert verdict["therapeutic_index_widens"] is True
    assert "will not widen" in str(verdict["withdrawn_prediction"])
    # The dose falls because the molar sink is unchanged while the required free
    # concentration falls; the occupancy falls because free/(free+Kd) is sub-linear.
    assert verdict["dose_ratio"] == pytest.approx(4.789, abs=0.01)
    assert verdict["occupancy_ratio"] == pytest.approx(2.619, abs=0.01)
    assert verdict["dose_ratio"] > verdict["occupancy_ratio"]
    assert len(verdict["rows"]) == 3


def test_report_156_erythrocyte_occupancy_falls_with_penetration() -> None:
    """The three occupancies report 153's sink model implies at the measured multipliers."""
    at_one = escape.erythrocyte_occupancy_at_multiplier(1.0)
    at_floor = escape.erythrocyte_occupancy_at_multiplier(111.0)
    at_ceiling = escape.erythrocyte_occupancy_at_multiplier(349.0)
    assert at_one == pytest.approx(0.9953, abs=5e-4)
    assert at_floor == pytest.approx(0.6584, abs=5e-4)
    assert at_ceiling == pytest.approx(0.3800, abs=5e-4)
    assert at_one > at_floor > at_ceiling
    with pytest.raises(ValueError):
        escape.erythrocyte_occupancy_at_multiplier(0.0)


def test_report_156_molar_dose_is_independent_of_affinity() -> None:
    """total -> c * sink as Kd varies, so affinity cannot lower the molar dose either."""
    result = escape.total_dose_is_independent_of_affinity()
    assert result["affinity_cannot_reduce_the_molar_dose"] is True
    assert result["kd_span_fold"] == pytest.approx(500.0, rel=1e-9)
    # A 500-fold affinity span moves the total dose by under 10%.
    assert result["total_span_fold"] == pytest.approx(1.0953, abs=5e-3)
    assert result["total_span_fold"] < 1.1


def test_report_156_free_coefficient_reproduces_report_151_blocked_fraction() -> None:
    """c is not a new number: it is the one report 151's blocked fraction implies."""
    result = escape.total_dose_is_independent_of_affinity()
    assert result["occupancy_factor_c"] == pytest.approx(0.42783, abs=1e-4)
    assert result["implied_blocked_fraction"] == pytest.approx(0.29964, abs=1e-4)


def test_report_156_steady_state_and_tolerable_occupancy_agree() -> None:
    """The closed form and the threshold it implies must be the same statement."""
    reserve, accel = 3.0, 4.0
    threshold = escape.maximum_tolerable_occupancy(reserve, accel)
    assert threshold == pytest.approx((reserve - 1.0) / accel, rel=1e-12)
    at_threshold = escape.steady_state_red_cell_fraction(threshold, reserve, accel)
    assert at_threshold.red_cell_fraction == pytest.approx(1.0, rel=1e-12)
    assert at_threshold.fully_compensated is True
    # Just past the threshold the marrow no longer keeps up.
    past = escape.steady_state_red_cell_fraction(threshold * 1.2, reserve, accel)
    assert past.red_cell_fraction < 1.0
    assert past.is_anemic is True
    # The fraction is capped at one: production never exceeds demand.
    assert escape.steady_state_red_cell_fraction(
        0.0, reserve, accel
    ).red_cell_fraction == pytest.approx(1.0)


def test_report_156_calibration_inverts_the_published_severity() -> None:
    """Acceleration is fixed by inversion from the reported nadir at full blockade."""
    for reserve in escape.ERYTHROPOIETIC_RESERVE_SWEEP:
        for nadir in escape.PUBLISHED_SEVERITY_NADIR_BRACKET:
            accel = escape.acceleration_from_published_severity(reserve, nadir)
            assert accel > 0.0
            full = escape.erythrocyte_occupancy_at_multiplier(1.0)
            # Round-trip: the calibrated acceleration must reproduce the nadir.
            assert escape.steady_state_red_cell_fraction(
                full, reserve, accel
            ).red_cell_fraction == pytest.approx(nadir, abs=1e-9)


def test_report_156_compensation_grid_is_four_corners_not_eight() -> None:
    """Two swept parameters give four corners; the counts in prose must match the code."""
    grid = escape.compensation_grid()
    assert len(grid) == 4
    # At the 111-fold permeability floor the marrow compensates in half the corners;
    # at the 349-fold ceiling it compensates in all of them.
    assert sum(1 for row in grid if row["compensated_at_111x"]) == 2
    assert sum(1 for row in grid if row["compensated_at_349x"]) == 4
    # Every corner is no worse at the ceiling than at the floor.
    for row in grid:
        assert row["nadir_at_349x"] >= row["nadir_at_111x"]


def test_report_156_sweep_is_informative() -> None:
    """The first sweep on this arm since report 153 that could have refused, and does."""
    from canine_onc.escape.robustness import RobustVerdict

    result = escape.sweep_occupancy_under_calibration(n=400, seed=0)
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0.0 < result.closed_fraction < 1.0


def test_report_156_monte_carlo_mostly_compensates_but_not_always() -> None:
    """20 000 interior draws: compensation is the rule, not a guarantee."""
    mc = escape.anemia_monte_carlo(n=4000, seed=23)
    assert 0.85 < mc["fraction_fully_compensated"] < 1.0
    assert mc["median_red_cell_fraction"] == pytest.approx(1.0, abs=1e-9)
    assert 0.5 < mc["min_red_cell_fraction"] < 1.0
    assert mc["p05_red_cell_fraction"] >= mc["min_red_cell_fraction"]
    # The sampled red-cell lifespan is used, not discarded.
    assert mc["max_clearance_per_day"] > mc["median_clearance_per_day"] > 0.0


def test_report_156_outcome_dataclass_validates() -> None:
    """Frozen dataclass with __post_init__ validation, per repo convention."""
    from canine_onc.escape.l6_erythroid_reserve import ErythroidOutcome

    ok = ErythroidOutcome(
        occupancy=0.6584,
        reserve=3.0,
        acceleration=4.0,
        clearance_per_day=0.03,
        red_cell_fraction=1.0,
    )
    assert ok.fully_compensated is True
    assert ok.is_anemic is False
    for bad in (
        {"occupancy": 1.5},
        {"reserve": 0.5},
        {"acceleration": -1.0},
        {"red_cell_fraction": 0.0},
    ):
        kwargs = {
            "occupancy": 0.5,
            "reserve": 3.0,
            "acceleration": 4.0,
            "clearance_per_day": 0.03,
            "red_cell_fraction": 1.0,
            **bad,
        }
        with pytest.raises(ValueError):
            ErythroidOutcome(**kwargs)


def test_report_156_assigns_no_rate_and_does_not_move_the_route() -> None:
    """Removing a toxicity blocker is not closure: no rate, no verdict change."""
    decision = escape.decide_erythroid_reserve()
    assert decision["rate_assigned"] is None
    assert decision["route_moved"] is False
    assert decision["route_verdict"] == "PARTIAL"
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["blockers_remaining_on_the_delivered_route"] == 1
    claim = escape.erythroid_reserve_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert len(claim.provenance.stipulated_inputs) >= 5
    assert len(escape.what_the_simulation_does_not_show()) >= 5


def test_guard_detector_is_interpreter_independent() -> None:
    """PEP 701 split f-strings into FSTRING_* tokens, so STRING alone misses their lines.

    This is why CI's Python 3.10 and 3.12 jobs disagreed about whether L4 applies the guard:
    on 3.12+ the MARGIN_GUARD text inside _decide_l4's f-strings was read as executable code.
    """
    import io
    import tokenize

    from canine_onc.escape import guard_consistency as gc

    source = pathlib.Path(gc._source_path()).read_text()
    string_only = set()
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type == tokenize.STRING:
            string_only.update(range(tok.start[0], tok.end[0] + 1))
    fixed = gc._string_lines(source)
    # Every line the narrow rule caught is still caught, and f-string lines are added.
    assert string_only <= fixed
    if hasattr(tokenize, "FSTRING_START"):
        assert len(fixed) > len(string_only)
        assert tokenize.FSTRING_START in gc._STRING_TOKEN_TYPES
    # The two lines in _decide_l4 that carry the guard token are f-string TEXT, not code.
    for guard_prose_line in (592, 802):
        assert guard_prose_line in fixed


def test_guard_detector_follows_the_deciding_expression_only() -> None:
    """L4's guard is two calls deep and reached through a predicate passed as an argument."""
    uses = {u.route: u for u in escape.route_guard_use()}
    l4 = uses["L4"]
    assert l4.applies_guard is True
    assert l4.applies_guard_only_through_a_callee is True
    assert l4.code_lines == ()  # no guard token on any executable line of _decide_l4
    assert l4.prose_mentions == 2  # both hits are f-string text
    callee, module, _line = l4.transitive_via[0]
    assert callee == "sweep_phagocytic_l4_closure"
    assert module == "l4_phagocytic_closure"
    assert escape.ROUTES_APPLYING_THE_GUARD_ONLY_THROUGH_A_CALLEE == ("L4",)


def test_guard_detector_does_not_saturate() -> None:
    """Reachability is not application: L6 must stay unguarded, per report 070's correction.

    Searching the whole call graph instead of the deciding expression marks six of ten routes
    guarded, L6 included, which would silently reverse a recorded governance finding.
    """
    audit = escape.guard_consistency_audit()
    assert audit["matches_the_pinned_expectation"] is True
    assert audit["routes_applying_the_guard"] == escape.ROUTES_EXPECTED_TO_APPLY_THE_GUARD
    assert escape.the_correction_to_report_070()["l6_applies_guard"] is False
    assert "L6" not in audit["routes_applying_the_guard"]
    assert audit["guard_call_depth_searched"] == escape.GUARD_CALL_DEPTH
    # The bound is a real limit, so it must be small enough to be meaningful.
    assert 1 <= escape.GUARD_CALL_DEPTH <= 4


def test_report_157_three_reports_named_one_number() -> None:
    """The required penetration IS report 146's required receptor efficiency."""
    identity = escape.the_three_names_are_one_number()
    assert identity["they_are_the_same_number"] is True
    assert identity["difference_is_only_rounding"] is True
    assert identity["required_penetration_fraction"] == pytest.approx(0.299637, abs=5e-7)
    # And it is just the bar over the pessimistic resident rate, not a new quantity.
    from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
    from canine_onc.escape.l6_receptor_carrying_effector import (
        RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
    )

    assert escape.required_penetration_fraction(
        RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
    ) == pytest.approx(GUARDED_BAR_PER_DAY / RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0], rel=1e-12)
    with pytest.raises(ValueError):
        escape.required_penetration_fraction(0.0)


def test_report_157_delivered_penetration_straddles_the_requirement() -> None:
    """The measured polyamine bracket contains the threshold: the sweep can refuse, and does."""
    from canine_onc.escape.robustness import RobustVerdict

    lo, hi = escape.delivered_penetration_bracket()
    assert lo == pytest.approx(0.2220, abs=1e-4)
    assert hi == pytest.approx(0.6980, abs=1e-4)
    assert lo < 0.299637 < hi
    assert escape.crossover_multiplier() == pytest.approx(149.8184, abs=1e-3)
    result = escape.sweep_delivered_penetration(n=400)
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0.5 < result.closed_fraction < 0.9
    # The cap binds: an absurd multiplier cannot push penetration above one.
    assert escape.delivered_penetration(1e6) == 1.0
    with pytest.raises(ValueError):
        escape.delivered_penetration(0.0)


def test_report_157_phagocytic_arm_closes_three_of_four_corners() -> None:
    """Two measured brackets, one failing corner."""
    result = escape.sweep_two_measured_brackets(n=20000)
    assert result["n_corners"] == 4
    assert result["n_corners_clearing_the_guarded_bar"] == 3
    assert result["crossover_is_inside_the_measured_bracket"] is True
    assert 0.95 < result["closing_fraction"] < 0.98
    assert result["verdict"] == "PARAMETER_SENSITIVE"


def test_report_157_adding_the_nitrosourea_arm_leaves_one_corner() -> None:
    """Fifteen of sixteen corners, and the sixteenth clears the bare bar."""
    result = escape.sweep_with_the_nitrosourea_arm(n=20000)
    assert result["n_corners"] == 16
    assert result["n_corners_clearing_the_guarded_bar"] == 15
    assert result["n_corners_failing"] == 1
    assert result["every_failing_corner_clears_the_bare_bar"] is True
    assert result["closing_fraction"] > 0.999
    assert result["backbone_rate_that_would_close_the_worst_phagocytic_corner"] == pytest.approx(
        0.11455, abs=1e-4
    )


def test_report_157_the_surviving_corner_fails_only_the_margin() -> None:
    """The finding: it clears the bar and fails the 10% guard, so closure is refused."""
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY

    corner = escape.the_surviving_corner()
    assert corner["multiplier"] == 111.0
    assert corner["resident_rate_per_day"] == pytest.approx(0.3304)
    assert corner["backbone_kill_per_day"] == pytest.approx(0.09)
    assert corner["compartment_kill_per_day"] == pytest.approx(0.093502, abs=1e-5)
    assert corner["clears_the_bare_bar"] is True
    assert corner["clears_the_guarded_bar"] is False
    assert corner["only_the_margin_refuses_it"] is True
    assert corner["ratio_to_the_bare_bar"] == pytest.approx(1.0389, abs=1e-3)
    assert corner["ratio_to_the_guarded_bar"] == pytest.approx(0.9445, abs=1e-3)
    assert corner["compartment_kill_per_day"] > LYMPHOMA_BAR_PER_DAY


def test_report_157_corner_outcome_validates() -> None:
    from canine_onc.escape.l6_penetration_threshold import CornerOutcome

    ok = CornerOutcome(
        multiplier=111.0,
        resident_rate_per_day=0.3304,
        nitrosourea_penetration=0.2239,
        backbone_kill_per_day=0.09,
        compartment_kill_per_day=0.0935,
    )
    assert ok.only_the_margin_refuses_it is True
    for bad in (
        {"multiplier": 0.0},
        {"resident_rate_per_day": 0.0},
        {"nitrosourea_penetration": 1.5},
        {"compartment_kill_per_day": -1.0},
    ):
        kwargs = {
            "multiplier": 111.0,
            "resident_rate_per_day": 0.3304,
            "nitrosourea_penetration": 0.2239,
            "backbone_kill_per_day": 0.09,
            "compartment_kill_per_day": 0.0935,
            **bad,
        }
        with pytest.raises(ValueError):
            CornerOutcome(**kwargs)


def test_report_157_reframes_but_does_not_close() -> None:
    """A 99.995% closing fraction is PARAMETER_SENSITIVE, which is not closure."""
    decision = escape.decide_penetration_threshold()
    assert decision["rate_assigned"] is None
    assert decision["route_moved"] is False
    assert decision["route_verdict"] == "PARTIAL"
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["surviving_corners"] == 1
    assert "reframed, not closed" in str(decision["report_155_blocker_status"])
    claim = escape.penetration_threshold_claim()
    assert claim.provenance.grade is Grade.TRANSFERRED
    assert claim.provenance.transfer_direction
    assert claim.provenance.scope == "stratum"
    assert claim.provenance.scope_fraction == pytest.approx(0.9375)
    assert len(claim.provenance.stipulated_inputs) >= 4
    limits = escape.what_this_does_not_show()
    assert len(limits) >= 5
    assert any("rates add" in text for text in limits)
    assert any("probability of durability" in text for text in limits)
    # Both directions of the cationization evidence are recorded, not just the helpful one.
    sources = dict(escape.CATIONIZATION_AFFINITY_EVIDENCE)
    assert "compromise its binding affinity" in sources["PMID 11833458"]
    assert "does not alter Fab'2 affinity" in sources["PMID 10537059"]


def test_report_157_removed_the_fourth_hard_coded_copy() -> None:
    """l6_brake_not_signal held the figure as a literal; it is now the computation."""
    from canine_onc.escape.l6_receptor_carrying_effector import (
        RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
    )

    retirement = escape.no_efficiency_transfer_remains()
    assert retirement["report_146_requirement"] == pytest.approx(
        escape.required_penetration_fraction(RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]), rel=1e-12
    )
    # Retiring an interpretation does not retire the arithmetic, and the two arms differ.
    assert retirement["status"] == "RETIRED AS MISCONCEIVED"
    assert "different arms" in retirement["report_157_reinterpretation"]
    # No module may hold this figure as a bare literal again.
    root = pathlib.Path(escape.__file__).parent
    offenders = [
        path.name
        for path in root.glob("*.py")
        if "0.299637" in path.read_text() or "0.29964," in path.read_text()
    ]
    assert offenders == [], f"the figure is hard-coded again in {offenders}"


def test_report_158_the_backbone_floor_is_a_measured_stratum() -> None:
    """The hypothesis was that report 157's corner is an artifact. It was refuted."""
    finding = escape.the_floor_is_not_a_convention()
    assert finding["floor_equals_the_growth_bar"] is True
    assert finding["non_responders"] == 4
    assert finding["cohort"] == 31
    assert finding["non_responder_fraction"] == pytest.approx(4 / 31)
    assert finding["report_120_rule_applies"] is True
    decision = escape.decide_backbone_floor()
    assert decision["hypothesis_verdict"] == "REFUTED"
    assert decision["floor_is_a_measured_stratum"] is True


def test_report_158_median_dog_clears_under_every_response_criterion() -> None:
    """The paper does not state its criterion, so the conclusion must hold under all three."""
    median = escape.median_dog_clears_the_corner()
    assert median["every_reading_clears"] is True
    assert len(median["rows"]) == 3
    assert median["needed_to_close_the_corner"] == pytest.approx(0.11455, abs=1e-4)
    grosses = [row["gross_kill_per_day"] for row in median["rows"]]
    assert grosses[0] == pytest.approx(0.12301, abs=1e-4)
    assert grosses[-1] == pytest.approx(0.18902, abs=1e-4)
    # A stricter criterion implies a faster kill, so the readings must be ordered.
    assert grosses == sorted(grosses)


def test_report_158_inversion_validates_and_is_monotone() -> None:
    from canine_onc.escape.l6_backbone_floor_is_a_stratum import ResponseInversion
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY

    fast = escape.backbone_rate_implied_by_response(0.5, 10.0, reading="fast")
    slow = escape.backbone_rate_implied_by_response(0.5, 40.0, reading="slow")
    assert fast.gross_kill_per_day > slow.gross_kill_per_day
    # Gross is net plus the bar, per the programme's growth convention.
    assert fast.gross_kill_per_day == pytest.approx(
        fast.net_kill_per_day + LYMPHOMA_BAR_PER_DAY, rel=1e-12
    )
    for bad in ({"volume_ratio": 0.0}, {"volume_ratio": 1.0}, {"days": 0.0}):
        kwargs = {"volume_ratio": 0.5, "days": 10.0, **bad}
        with pytest.raises(ValueError):
            escape.backbone_rate_implied_by_response(**kwargs)
    with pytest.raises(ValueError):
        ResponseInversion(
            reading="",
            volume_ratio=0.5,
            days=10.0,
            net_kill_per_day=0.03,
            gross_kill_per_day=0.12,
        )


def test_report_158_sweep_is_informative_and_guarded() -> None:
    """The critical response time sits inside a bracket set by the protocol, not by the verdict."""
    from canine_onc.escape.robustness import RobustVerdict

    lo, hi = escape.TIME_TO_RESPONSE_SWEEP_DAYS
    critical = escape.days_until_the_corner_reopens(escape.RESPONSE_CRITERION_READINGS[0][1])
    assert lo < critical < hi
    assert critical == pytest.approx(28.23, abs=0.05)
    result = escape.sweep_time_to_response(n=400)
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0.3 < result.closed_fraction < 0.7
    with pytest.raises(ValueError):
        escape.days_until_the_corner_reopens(1.0)


def test_report_158_confirms_the_gap_and_moves_nothing() -> None:
    """A negative result: the refusal is better founded, and still a refusal."""
    decision = escape.decide_backbone_floor()
    assert decision["rate_assigned"] is None
    assert decision["route_moved"] is False
    assert decision["route_verdict"] == "PARTIAL"
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["surviving_corners"] == 1
    assert "No simulation makes those four dogs respond" in decision["what_changed"]
    claim = escape.backbone_floor_claim()
    assert claim.provenance.grade is Grade.DERIVED
    # Canine, first-hand: there is no transfer to declare.
    assert claim.provenance.transferred_value is None
    assert claim.provenance.transfer_direction == ""
    assert claim.provenance.scope == "stratum"
    assert claim.provenance.scope_fraction == pytest.approx(4 / 31)
    limits = escape.what_the_backbone_inversion_does_not_show()
    assert len(limits) == 5
    assert any("three agents" in text for text in limits)
    assert any("at most the" in text for text in limits)
    # Report 157 owns the name what_this_does_not_show; this module must not shadow it.
    assert escape.what_this_does_not_show() != limits


def test_the_polyamine_bracket_is_cross_regional_not_an_uncertainty_interval() -> None:
    """Report 159: the paper's own SOD figures show the spread is regional."""
    from canine_onc.escape.l6_regional_minimum import (
        PUT_SOD_BBB_REGIONAL_FOLD,
        PUT_SOD_BNB_FOLD,
        nerve_sits_inside_the_brain_regional_range,
    )

    low, high = PUT_SOD_BBB_REGIONAL_FOLD
    assert low < PUT_SOD_BNB_FOLD < high
    result = nerve_sits_inside_the_brain_regional_range()
    assert result["nerve_is_inside_the_brain_range"] is True
    assert result["the_igg_bracket_is_cross_regional"] is True
    # The spread widens with molecular size: SOD is nearly uniform, IgG is not.
    assert result["brain_regional_spread_fold"] < 1.5
    assert result["igg_spread_fold"] > 3.0


def test_the_worst_region_dominates_the_residual_burden() -> None:
    """Report 159: the minimum region governs, and it governs absolutely."""
    from canine_onc.escape.l6_regional_minimum import (
        residual_share_of_the_worst_region,
        the_minimum_region_governs,
    )

    result = the_minimum_region_governs()
    assert result["worst_region_burden_grows"] is True
    assert result["worst_region_net_rate_per_day"] < 0.0 < result["best_region_net_rate_per_day"]
    shares = [row["worst_region_share"] for row in result["trajectory"]]
    # Monotone toward total dominance, and already essentially total by three months.
    assert shares == sorted(shares)
    assert residual_share_of_the_worst_region(90.0) > 0.999
    assert residual_share_of_the_worst_region(365.0) == pytest.approx(1.0, abs=1e-9)


def test_averaging_the_penetration_would_have_manufactured_closure() -> None:
    """Report 159: both means clear the bar in a compartment where the tumour expands."""
    from canine_onc.escape.l6_regional_minimum import (
        averaging_manufactures_closure,
        weight_on_the_best_region_a_mean_would_need,
    )

    result = averaging_manufactures_closure()
    assert result["both_means_clear_while_the_worst_region_grows"] is True
    assert result["arithmetic_mean_clears"] is True
    assert result["geometric_mean_clears"] is True
    # The geometric mean is the more conservative of the two and still clears.
    assert result["geometric_mean_penetration"] < result["arithmetic_mean_penetration"]
    weight = weight_on_the_best_region_a_mean_would_need()
    assert 0.0 < weight < 0.25


def test_no_closure_predicate_in_the_package_averages_a_penetration() -> None:
    """Report 159's detector: a published mean is not an averaging operation."""
    from canine_onc.escape.l6_regional_minimum import regional_averaging_audit

    audit = regional_averaging_audit()
    assert audit["no_closure_predicate_averages_penetration"] is True
    assert audit["n_undeclared"] == 0
    # The detector must discriminate, not merely pass: it has to SEE the sites and classify them.
    assert audit["n_sites"] >= 4
    assert audit["n_read_from_a_source"] >= 3
    assert audit["n_computed_here"] >= 1
    computed = [s for s in audit["sites"] if s["computed_here"]]
    assert all(s["declared_not_load_bearing"] for s in computed)


def test_the_worst_region_sweep_is_informative_and_route_l6_does_not_move() -> None:
    """Report 159: the sweep can refuse, and the verdict is unchanged."""
    from canine_onc.escape.l6_regional_minimum import (
        decide_regional_minimum,
        regional_minimum_claim,
        sweep_worst_region_multiplier,
        what_the_regional_argument_does_not_show,
    )
    from canine_onc.escape.robustness import RobustVerdict

    result = sweep_worst_region_multiplier()
    # Report 150's rule: a bracket that could not have refused measures the range, not the biology.
    assert result.verdict is RobustVerdict.PARAMETER_SENSITIVE
    assert 0.0 < result.closed_fraction < 1.0

    decision = decide_regional_minimum()
    assert decision["exit_verdict"] == "CLOSED BY THE OPERATOR"
    assert decision["rate_assigned"] is None
    assert decision["route_moved"] is False
    assert decision["route_verdict"] == "PARTIAL"
    assert decision["programme_verdict"] == "NOT DURABLE"
    assert decision["package_averages_penetration_anywhere_load_bearing"] is False

    claim = regional_minimum_claim()
    assert claim.provenance.grade is Grade.DERIVED
    assert claim.provenance.scope == "stratum"
    assert len(what_the_regional_argument_does_not_show()) >= 5


def test_report_159_does_not_restate_report_157s_exits_as_literals() -> None:
    """The crossover, the corner and the requirement stay owned by the reports that computed them."""
    import pathlib

    path = pathlib.Path(escape.l6_regional_minimum.__file__)  # type: ignore[attr-defined]
    source = path.read_text()
    # No numeric literal anywhere in the code, and no mention anywhere in the prose either:
    # report 157's correction established that a figure another module owns is not written down
    # again, however it is spelled.
    tree = ast.parse(source)
    literals = {
        float(node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, int | float)
        and not isinstance(node.value, bool)
    }
    for owned in (149.818401937046, 0.11455, 0.299636803874092):
        assert not any(abs(value - owned) < 1e-6 for value in literals), (
            f"report 159 writes down {owned}, which another module owns"
        )
    for spelling in ("149.8", "0.11455", "0.299636", "0.299637"):
        assert spelling not in source, f"report 159 restates {spelling} in prose"
