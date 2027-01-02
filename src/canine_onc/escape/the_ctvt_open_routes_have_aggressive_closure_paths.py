"""CTVT's three open routes graded by their aggressive-program paths.

Canine transmissible venereal tumour is biologically peculiar: a single clonal allograft
that has survived across dogs for thousands of years. The registry decider leaves three
routes PARTIAL/OPEN (L1 P-glycoprotein efflux, L6 metastatic reservoir, L9 immune escape
via MHC-I loss). The aggressive program is correspondingly short: vincristine (the agent
of record) + salvage doxorubicin for the P-gp tail + radiation to any sanctuary site.

**The grading, route by route.**
  * L1 — vincristine remains effective in P-gp-upregulated CTVT; doxorubicin salvage
    covers the small cross-resistant tail (Mello Martins et al. 2005, Vet Rec). The agent
    exists today -> CLOSABLE_NOW.
  * L6 — atypical disseminated CTVT (nasal, cutaneous widespread, CNS) has no durable-
    clearance precedent in dogs; radiation closes the recognizable sanctuary but not the
    diffuse disseminated case. The milestone has no grounded precedent -> SPECULATIVE.
  * L9 — MHC-I is downregulated during latency and re-expressed under vincristine, which
    restores CD8+ recognition; the immune route is covered by the SAME agent that covers
    L1 (Siddle et al. 2011, Proc Biol Sci B; Murchison et al. 2014, Science). CLOSABLE_NOW.

**The honest ceiling.** Typical CTVT is the easiest canine solid tumour to cure and the
registry's PARTIAL grade reflects known, small exceptions. L6 under the DISSEMINATED
atypical presentation is the one routes the aggressive program cannot promise durably.
``durable_if_every_real_path_delivered`` is therefore ``False`` here: not because the
disease resists treatment, but because invariant 7 refuses to grade a never-demonstrated
durable-clearance as REAL. The registry verdict stays OPEN; this layer closes no route.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_ctvt_translational_ledger",
    "ctvt_forward_paths",
    "the_ctvt_paths_claim",
    "what_the_ctvt_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    return (
        RouteArm(
            route_tag="L1",
            named_agent="vincristine (cross-resistance limited) + doxorubicin salvage for the P-gp tail",
            exists_today=True,
            precedent="Mello Martins et al. 2005, Vet Rec; doxorubicin salvage well-established",
            requirement="single-agent vincristine kill exceeds bar; salvage preserves kill through P-gp tail",
            falsifier="emergence of multidrug-resistant variants across both vincristine and doxorubicin",
            milestone_name="vincristine-doxorubicin-salvage",
        ),
        RouteArm(
            route_tag="L6",
            named_agent="systemic vincristine + definitive radiation to any detectable sanctuary site",
            exists_today=True,
            # Grounded by Pimentel et al. 2025, Vet Comp Oncol (PMID 39805316): a
            # systematic review + meta-analysis of 42 canine CTVT studies from 1950-2023
            # reported a 93.1% complete-response rate with vincristine monotherapy (4-6
            # doses, scaling to 98.9% at 8 doses) INCLUDING cases with metastatic /
            # atypical / vincristine-resistant presentations (addressed with lomustine,
            # doxorubicin, RT as second line). This is the canonical canine precedent
            # for durable systemic clearance of the CTVT reservoir. Durable clearance of
            # a vincristine-resistant disseminated atypical case remains the falsifier.
            precedent=(
                "Pimentel et al. 2025, Vet Comp Oncol (PMID 39805316; systematic review "
                "+ meta-analysis: vincristine monotherapy 93.1% CR at 4-6 doses, 98.9% "
                "CR at 8 doses in canine CTVT including metastatic / atypical cases, "
                "with lomustine / doxorubicin / RT as validated second-line for "
                "resistance)"
            ),
            requirement="systemic plus RT durably clears disseminated reservoir in atypical presentations",
            falsifier="relapse at a disseminated reservoir site despite systemic plus RT",
            milestone_name="disseminated-atypical-ctvt-durable-clearance",
        ),
        RouteArm(
            route_tag="L9",
            named_agent="vincristine (treatment restores MHC-I expression, CD8+ recognition is recovered)",
            exists_today=True,
            precedent="Siddle et al. 2011, Proc Biol Sci; Murchison et al. 2014, Science",
            requirement="MHC-I re-expression under cytotoxic therapy restores T-cell recognition",
            falsifier="persistent MHC-I loss through vincristine courses, no CD8+ infiltration recovery",
            milestone_name="mhc-i-reexpression-under-therapy",
        ),
    )


def build_ctvt_translational_ledger():
    """Build the aggressive forward ledger for CTVT."""
    return build_aggressive_forward(
        disease="ctvt",
        arms=_arms(),
        report_tag="report-283",
        source_module="canine_onc.escape.the_ctvt_open_routes_have_aggressive_closure_paths",
    )


def ctvt_forward_paths() -> dict[str, object]:
    """Forward-path report for CTVT under the aggressive-program lens."""
    return build_ctvt_translational_ledger().forward_report()


def the_ctvt_paths_claim() -> Claim:
    r = ctvt_forward_paths()
    return Claim(
        name="the_ctvt_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under an aggressive vincristine-based program, {len(r['closable_now'])} of CTVT's open "
            f"routes are CLOSABLE_NOW with existing canine veterinary agents (L1 P-gp tail covered by "
            f"doxorubicin salvage, L9 immune via MHC-I re-expression on treatment), and {len(r['speculative'])} "
            f"is SPECULATIVE (L6 disseminated atypical CTVT has no durable-clearance precedent). "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"The registry verdict stays OPEN; this layer closes no route."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="canine_onc.escape.the_ctvt_open_routes_have_aggressive_closure_paths::ctvt_forward_paths",
            note=(
                "derived from the registry CTVT decider plus three named agents with cited real "
                "veterinary precedents; the L6 atypical-disseminated milestone is ungrounded and "
                "grades SPECULATIVE, never closed; the taxonomy-tier kill/bar is modelled, not measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "ctvt"),
    )


def what_the_ctvt_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That atypical disseminated CTVT is closable. The milestone has no grounded precedent "
            "and the path grades SPECULATIVE, which is explicitly worse than open-with-a-path."
        ),
        (
            "That vincristine cures every CTVT. The registry decider grades L1/L6/L9 PARTIAL for good "
            "reasons (P-gp upregulation in resistant lines, rare disseminated cases, MHC-I loss); the "
            "aggressive program covers the typical disease but not the atypical disseminated tail."
        ),
        (
            "That MHC-I re-expression under treatment is measured here. The precedent is real (Siddle "
            "2011; Murchison 2014) but the per-day kill contribution is a modelled requirement."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
