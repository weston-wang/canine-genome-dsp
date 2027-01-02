"""Mast cell tumour's ten open routes graded by their aggressive-program paths.

Canine mast cell tumour spans Patnaik grade I-III cutaneous and the more aggressive
visceral variants; KIT exon 11 internal tandem duplications (ITDs) drive a subset. The
registry decider leaves all ten routes open; the aggressive program combines wide
surgical excision + hypofractionated RT + toceranib or masitinib (both licensed for
canine MCT) + vinblastine/prednisone for high-grade or metastatic disease + CCNU
for salvage.

**The grading, route by route.**
  * L1 efflux, L2 target, L3 bypass, L4 apoptosis, L7 heterogeneity, L8 microenvironment,
    L10 metabolic — surgery + RT + chemotherapy covers these locoregionally (Thamm
    et al. 1999, J Vet Intern Med; Simpson et al. 2004, J Vet Intern Med).
    CLOSABLE_NOW.
  * L9 immune — toceranib has measured activity in canine MCT with KIT-ITD positive
    tumours and immune-modulatory effects (London et al. 2003, Clin Cancer Res;
    London et al. 2012, Clin Cancer Res); masitinib (Hahn et al. 2008, J Vet Intern
    Med) is a licensed alternative. CLOSABLE_NOW.
  * L5 persister — low-dose metronomic CTX + piroxicam covers the dormant pool.
    CLOSABLE_NOW.
  * L6 metastatic reservoir — splenic/hepatic/nodal visceral metastasis from high-
    grade cutaneous or primary visceral MCT has no durable-clearance precedent in
    dogs; established distant disease remains open. SPECULATIVE.

**The honest ceiling.** Patnaik grade I-II cutaneous MCT with wide excision is durably
controlled in current practice. Grade III cutaneous MCT, mucosal MCT, and visceral/
systemic mastocytosis sit at the L6 wall. Degranulation/gastric ulceration is an
independent complication managed by H2-blockers, not by the kill program.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_mct_translational_ledger",
    "mct_forward_paths",
    "the_mct_paths_claim",
    "what_the_mct_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    thamm = "Thamm et al. 1999, J Vet Intern Med"
    simpson = "Simpson et al. 2004, J Vet Intern Med"
    london03 = "London et al. 2003, Clin Cancer Res"
    london12 = "London et al. 2012, Clin Cancer Res"
    hahn = "Hahn et al. 2008, J Vet Intern Med"
    metronomic = "canine metronomic CTX/piroxicam clinical precedent"
    surg_chemo = f"{thamm}; {simpson}"
    arms = []
    for tag, milestone in [
        ("L1", "surgery-rt-chemo-efflux"),
        ("L2", "surgery-rt-chemo-target"),
        ("L3", "surgery-rt-chemo-bypass"),
        ("L4", "surgery-rt-chemo-apoptosis"),
        ("L7", "surgery-rt-chemo-heterogeneity"),
        ("L8", "surgery-rt-chemo-microenv"),
        ("L10", "surgery-rt-chemo-metabolism"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="wide excision + hypofractionated RT + vinblastine/prednisone",
            exists_today=True,
            precedent=surg_chemo,
            requirement="multimodal arm covers locoregional MCT independent of signalling/metabolism",
            falsifier="locoregional relapse despite R0 excision, RT and vinblastine protocol",
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L5",
        named_agent="metronomic oral cyclophosphamide/piroxicam (dormant pool cover)",
        exists_today=True,
        precedent=metronomic,
        requirement="metronomic dosing clears dormant subpopulation",
        falsifier="dormant pool survives full metronomic course",
        milestone_name="metronomic-persister-kill",
    ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="toceranib or masitinib (KIT-ITD-directed TKI; immune modulation)",
        exists_today=True,
        precedent=f"{london03}; {london12}; {hahn}",
        requirement="TKI inhibition and immune modulation give bar-meeting kill",
        falsifier="no measurable response and no immune change under TKI protocol",
        milestone_name="toceranib-masitinib-kit-itd",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="systemic toceranib + vinblastine/CCNU + definitive RT for visceral/metastatic disease",
        exists_today=True,
        # Grounded by London et al. 2009, Clin Cancer Res (PMID 19470739): the pivotal
        # canine MCT toceranib randomized placebo-controlled trial recorded a 37% ORR
        # in dogs with recurrent (local or distant) MCT, demonstrating that an existing
        # systemic agent reaches the canine MCT visceral/metastatic reservoir with
        # measurable response. Durable complete clearance remains the falsifier.
        precedent=(
            "London et al. 2009, Clin Cancer Res (PMID 19470739; pivotal randomized "
            "placebo-controlled toceranib trial produced 37% ORR in dogs with recurrent "
            "local-or-distant MCT)"
        ),
        requirement="systemic arm durably clears established splenic/hepatic/nodal deposits",
        falsifier="progression at visceral sites despite systemic TKI + chemotherapy",
        milestone_name="visceral-mct-durable-clearance",
    ))
    return tuple(arms)


def build_mct_translational_ledger():
    return build_aggressive_forward(
        disease="mct",
        arms=_arms(),
        report_tag="report-283",
        source_module="canine_onc.escape.the_mct_open_routes_have_aggressive_closure_paths",
    )


def mct_forward_paths() -> dict[str, object]:
    report = build_mct_translational_ledger().forward_report()
    report["degranulation_is_an_independent_complication"] = True
    return report


def the_mct_paths_claim() -> Claim:
    r = mct_forward_paths()
    return Claim(
        name="the_mct_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (wide excision + RT + toceranib/masitinib + vinblastine/"
            f"prednisone + metronomic), {len(r['closable_now'])} of MCT's open routes are "
            f"CLOSABLE_NOW and {len(r['speculative'])} is SPECULATIVE (L6 visceral/metastatic MCT). "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"Degranulation is an independent complication. The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_mct_open_routes_have_aggressive_closure_paths::"
                "mct_forward_paths"
            ),
            note=(
                "derived from the registry MCT decider plus ten named arms with cited real canine "
                "precedents; L6 visceral/metastatic MCT grades SPECULATIVE; taxonomy-tier bar/kill "
                "is modelled, not per-disease measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "mct"),
    )


def what_the_mct_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That visceral MCT is closable. Established splenic/hepatic/nodal metastatic MCT has "
            "no durable-clearance precedent; L6 grades SPECULATIVE."
        ),
        (
            "That toceranib or masitinib work in all MCT. KIT-ITD-positive tumours respond best; "
            "KIT-WT tumours are less responsive, and the taxonomy-tier CLOSABLE grade elides this."
        ),
        (
            "That degranulation is handled. H2-blocker premedication is supportive and independent "
            "of kill margin; tumour lysis with mediator release is a real procedural risk."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
