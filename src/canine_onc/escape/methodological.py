"""The platform's OWN escape hatches, audited as a decidable conjunction.

The escape-closure method applies to the tumour (can it evade the therapy?) and,
just as importantly, to *this software* (can a result look good without being
good?). This module enumerates the ways a computational combination-discovery
platform can appear to succeed spuriously -- the methodological escape hatches --
and closes each with an executable control or records it honestly as OPEN.

This operationalises the mission's validation mandate (section 10: negative and
randomized-label controls, leakage prevention, baselines, no fabrication) as a
conjunction over named routes, reusing :mod:`canine_onc.escape.routes`. A closed
route cites the control (a test or module) as its evidence -- a passing control
is a *measurement* of the software's behaviour. The verdict is deterministic:
the platform is methodologically closed IFF every hatch is closed. It is not,
yet, and the ledger says exactly which hatches are still open rather than
implying the results are clean.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["methodological_ledger"]


def _control(name: str, statement: str, test_or_module: str) -> Claim:
    """A passing in-repo control graded MEASURED (the software is observed to behave)."""
    return Claim(
        name=name,
        statement=statement,
        provenance=Provenance(Grade.MEASURED, source=test_or_module,
                              note="a passing in-repo control is a measurement of the software"),
    )


def methodological_ledger() -> ClosureLedger:
    """Audit of the platform's spurious-success routes."""
    routes = (
        EscapeRoute("M1", "data leakage / train-test contamination", "leakage",
                    "mission:section10", "mission-section-10"),
        EscapeRoute("M2", "circularity: scoring recovers fed-in protocol membership", "circularity",
                    "self-audit", "self-audit"),
        EscapeRoute("M3", "trivial baseline: method never compared to a conventional one", "baseline",
                    "BENCHMARKS.md", "BENCHMARKS.md"),
        EscapeRoute("M4", "synthetic data presented as biological validation", "synthetic",
                    "self-audit", "self-audit"),
        EscapeRoute("M5", "metric gaming: cherry-picking the favourable synergy metric", "metric",
                    "self-audit", "self-audit"),
        EscapeRoute("M6", "multiple-hypothesis inflation across the combination space", "multiplicity",
                    "mission:section10", "mission-section-10"),
        EscapeRoute("M7", "selection bias: candidate universes built from our own list", "selection",
                    "self-audit", "self-audit"),
        EscapeRoute("M8", "overstating closure (calling 'open' 'closed')", "overstatement",
                    "self-audit", "self-audit"),
        EscapeRoute("M9", "provenance drift / fabricated citation", "provenance",
                    "self-audit", "self-audit"),
    )
    by_tag = {r.tag: r for r in routes}

    closures = [
        # M2: CHOP/protocol membership is used ONLY to label novelty, never as an
        # objective -- verified by test. Objectives are target/network/evidence/tox.
        RouteClosure(by_tag["M2"], ClosureStatus.CLOSED,
                     "reproduces_protocol flag excluded from the objective vector",
                     _control("no-circularity", "protocol membership does not enter scoring",
                              "tests/test_onc_combination.py::test_novelty_flagging_against_protocol")),
        # M4: synthetic generators are named synthetic_* and results are labelled
        # software-verification, separated from biology in RESEARCH_STATUS.
        RouteClosure(by_tag["M4"], ClosureStatus.CLOSED,
                     "synthetic_* naming + 'unvalidated' labelling + status separation",
                     _control("synthetic-labelled", "synthetic data never presented as biology",
                              "tests/test_onc_escape.py::test_synthetic_generators_are_named")),
        # M5: all five synergy metrics are reported and their disagreement is
        # surfaced; ranking is Pareto over non-collapsed objectives (no tunable score).
        RouteClosure(by_tag["M5"], ClosureStatus.CLOSED,
                     "all metrics reported; Pareto over non-collapsed objectives",
                     _control("no-metric-gaming", "no single tunable score; metrics not cherry-picked",
                              "tests/test_onc_synergy.py::test_hsa_vs_bliss_disagree_by_design")),
        # M8: closure cannot be asserted on sub-bar evidence (structural), and the
        # odds guard refuses a probability-as-verdict.
        RouteClosure(by_tag["M8"], ClosureStatus.CLOSED,
                     "RouteClosure refuses CLOSED on sub-bar evidence; forbid_odds guard",
                     _control("no-overstatement", "cannot grade a sub-bar route CLOSED",
                              "tests/test_onc_escape.py::test_cannot_close_on_subbar_evidence")),
        # M9: provenance is required; experimental claims must cite a PMID.
        RouteClosure(by_tag["M9"], ClosureStatus.CLOSED,
                     "Provenance requires a source; experimental->PMID enforced",
                     _control("provenance-required", "no claim without provenance",
                              "tests/test_onc_cancers.py::test_experimental_claims_cite_a_pmid")),
        # M3: PARTIAL -- synergy math beats analytical nulls, but the combination
        # RANKING has no biological baseline yet (no canine combination data).
        # The derived kill-vs-bar margin now gives an analytical closure baseline
        # (out-kill-regrowth beats 'does the drug hit a target'); the biological
        # ranking baseline is still absent.
        RouteClosure(by_tag["M3"], ClosureStatus.PARTIAL,
                     "synergy math + derived kill-vs-bar margin vs analytical nulls; "
                     "biological ranking baseline pending",
                     _control("baseline-partial", "math + margin baselines pass; biological baseline absent",
                              "tests/test_onc_escape.py::test_margin_decides_closure_and_cannot_assert_past_arithmetic"),
                     sites_open=("combination-ranking-vs-biological-baseline",)),
        # M7: CLOSED -- the escape universe is diffed vs Hallmarks/Holohan (audit.py) AND the drug
        # universe is now diffed BY MECHANISM vs the external WHO ATC L01 taxonomy (report 270):
        # the catalogue populates all seven L01 antineoplastic families, so its drug categories are
        # externally anchored, not self-invented. Level-3 sub-class coverage gaps are reported by the
        # control, not a bias in the category set (which is what M7 is about).
        RouteClosure(by_tag["M7"], ClosureStatus.CLOSED,
                     "escape universe diffed vs Hallmarks/Holohan; drug universe diffed vs ATC L01 "
                     "(all 7 level-2 families populated)",
                     _control("selection-closed",
                              "both universes diffed against named external taxonomies",
                              "canine_onc.escape.the_drug_universe_is_complete_against_atc_l01")),
        # M1: OPEN -- no ML model is trained in canine_onc yet (Phase 5), so there
        # is no leakage control to exercise; the requirement is named, not met.
        RouteClosure(by_tag["M1"], ClosureStatus.OPEN,
                     "none (patient/study-level holdouts required when Phase-5 ML lands)", None),
        # M6: PARTIAL -- the LIVE facet (selection inflation in the deterministic Pareto ranking) is
        # now controlled by a randomized-label null (report 271): the "novel frontier" is selective,
        # smaller than a column-permutation null of the same marginals at a small one-sided tail
        # probability, so "on the frontier" is not mere high-dimensional inflation. The LATENT facet --
        # p-value multiple-testing correction -- stays open until the platform emits a hypothesis test.
        RouteClosure(by_tag["M6"], ClosureStatus.PARTIAL,
                     "randomized-label null shows the Pareto frontier is selective; p-value correction "
                     "still required once any hypothesis test is emitted",
                     _control("multiplicity-partial",
                              "selection-inflation control passes; p-value correction pending",
                              "canine_onc.escape.the_frontier_is_selective_under_a_label_shuffle_null"),
                     sites_open=("p-value-correction-when-tests-are-emitted",)),
    ]
    return ClosureLedger("platform", "canine_onc methodological self-audit", tuple(closures))
