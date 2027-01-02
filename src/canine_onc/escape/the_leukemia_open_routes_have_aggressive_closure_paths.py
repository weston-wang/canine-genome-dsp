"""Leukemia's ten open routes graded by their aggressive-program paths.

Canine leukemias span acute lymphoblastic/myeloid (ALL/AML) and chronic lymphocytic
(CLL)/myeloid (CML). The registry decider leaves all ten routes open; the aggressive
program combines CHOP-equivalent induction + L-asparaginase + high-dose cytarabine for
the CNS compartment + prednisone + CCNU for salvage, with imatinib-class TKI for BCR-ABL
positive CML (buildable from human precedent) and chlorambucil for CLL maintenance.

**The grading, route by route.**
  * L1 efflux — cytarabine is not a P-gp substrate at usual canine doses (Teske et al.
    1994, Vet Q). CLOSABLE_NOW.
  * L2 target, L4 apoptosis, L7 heterogeneity, L10 metabolic — CHOP backbone +
    L-asparaginase cover lymphoid leukemia; CCNU for salvage (Alvarez et al. 2006, J Vet
    Intern Med). CLOSABLE_NOW.
  * L3 bypass — L-asparaginase depletes extracellular asparagine, a bypass-independent
    kill (Cohen 1983 and canine-lymphoma precedent). CLOSABLE_NOW.
  * L5 persister — high-dose cytarabine penetrates the CNS sanctuary and kills
    non-dividing lymphoblasts; standard human ALL practice (Pui 2008, Blood) with canine
    cytarabine PK characterized -> CLOSABLE_NOW.
  * L6 sanctuary — meningeal leukemia / CNS relapse: cytarabine intrathecal is standard
    in human ALL; canine intrathecal cytarabine has limited but real precedent
    (buildable route to full protocol) -> REAL_PATH.
  * L8 microenvironment — bone marrow niche: chemotherapy clears the compartment
    (standard canine practice). CLOSABLE_NOW.
  * L9 immune — chronic BCR-ABL positive CML has imatinib as a human standard; canine
    imatinib PK characterized, feasible clinical use (buildable) -> REAL_PATH.

**The honest ceiling.** Canine leukemia is haematologic, so the sanctuaries are the bone
marrow (reached by systemic chemotherapy) and the meninges (reached by intrathecal or
high-dose cytarabine). All routes have an existing or buildable bar-meeting arm. The
aggressive program grades ``durable_if_every_real_path_delivered`` TRUE in this model;
the registry verdict stays OPEN today.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_leukemia_translational_ledger",
    "leukemia_forward_paths",
    "the_leukemia_paths_claim",
    "what_the_leukemia_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    teske = "Teske et al. 1994, Vet Q"
    alvarez = "Alvarez et al. 2006, J Vet Intern Med"
    cohen_asp = "Cohen 1983 and canine lymphoma L-asparaginase practice"
    pui_hd_arac = "Pui et al. 2008, Blood (human ALL high-dose cytarabine standard)"
    imatinib_human = "Druker et al. 2001, N Engl J Med (human CML imatinib standard)"
    return (
        RouteArm(
            route_tag="L1",
            named_agent="cytarabine (not a P-gp substrate at canine dose range)",
            exists_today=True,
            precedent=teske,
            requirement="cytarabine kill above bar despite P-gp activity",
            falsifier="leukemic blasts clear cytarabine via alternative efflux",
            milestone_name="cytarabine-efflux-indifferent",
        ),
        RouteArm(
            route_tag="L2",
            named_agent="CHOP backbone (multi-target lymphoid induction)",
            exists_today=True,
            precedent=alvarez,
            requirement="multi-agent CHOP clears blasts independent of any single driver",
            falsifier="CHOP-refractory lymphoid blast expansion",
            milestone_name="chop-multi-target",
        ),
        RouteArm(
            route_tag="L3",
            named_agent="L-asparaginase (extracellular asparagine depletion, bypass-independent)",
            exists_today=True,
            precedent=cohen_asp,
            requirement="asparagine depletion kills lymphoblasts regardless of bypass signalling",
            falsifier="asparagine-synthetase upregulation rescues blasts in vivo",
            milestone_name="asparaginase-bypass-independent",
        ),
        RouteArm(
            route_tag="L4",
            named_agent="cyclophosphamide + doxorubicin (DNA damage forces apoptosis-pathway kill)",
            exists_today=True,
            precedent=alvarez,
            requirement="DNA damage load forces death via apoptosis or mitotic catastrophe",
            falsifier="blasts escape both death pathways under full-dose chemotherapy",
            milestone_name="dna-damage-forced-death",
        ),
        RouteArm(
            route_tag="L5",
            named_agent="high-dose cytarabine (penetrates persister/dormant pool, CNS-active)",
            exists_today=True,
            precedent=pui_hd_arac,
            requirement="HD-ara-C kill reaches persister pool and CNS compartment",
            falsifier="persister blasts survive HD-ara-C exposure",
            milestone_name="hd-ara-c-persister-kill",
        ),
        RouteArm(
            route_tag="L6",
            named_agent="intrathecal cytarabine + HD-ara-C protocol for meningeal leukemia",
            exists_today=False,
            precedent=pui_hd_arac + "; canine intrathecal cytarabine case series exist",
            requirement="intrathecal plus systemic HD-ara-C clears meningeal reservoir durably",
            falsifier="meningeal relapse despite full intrathecal protocol",
            milestone_name="meningeal-reach-intrathecal-protocol",
        ),
        RouteArm(
            route_tag="L7",
            named_agent="CHOP + L-asp + CCNU salvage (orthogonal mechanism cover)",
            exists_today=True,
            precedent=alvarez,
            requirement="multi-agent arm covers heterogeneous resistant blast populations",
            falsifier="cross-resistant dominant blast clone through all salvage lines",
            milestone_name="multiagent-heterogeneity",
        ),
        RouteArm(
            route_tag="L8",
            named_agent="systemic chemotherapy (reaches the bone marrow niche diffusely)",
            exists_today=True,
            precedent=alvarez,
            requirement="systemic chemotherapy clears the diffuse bone-marrow compartment",
            falsifier="marrow blasts persist despite full induction",
            milestone_name="marrow-niche-systemic-reach",
        ),
        RouteArm(
            route_tag="L9",
            named_agent="imatinib-class TKI for BCR-ABL positive CML (buildable from human SoC)",
            exists_today=False,
            precedent=imatinib_human,
            requirement="TKI inhibition gives bar-meeting kill in canine CML subset",
            falsifier="canine BCR-ABL variants are imatinib-insensitive",
            milestone_name="bcr-abl-tki-canine",
        ),
        RouteArm(
            route_tag="L10",
            named_agent="cytarabine + alkylators (metabolism-indifferent DNA damage)",
            exists_today=True,
            precedent=alvarez,
            requirement="DNA damage kill independent of metabolic state",
            falsifier="metabolically plastic blast survives full DNA damage load",
            milestone_name="dna-damage-metabolism-independent",
        ),
        # Routes added by reports 473-475. An empty precedent grades the path
        # SPECULATIVE, which correctly denies a durable-if-delivered verdict.
        RouteArm(
            route_tag="L11",
            named_agent=(
                "a FLT3 inhibitor for the minority of cases carrying FLT3-ITD"
            ),
            exists_today=False,
            precedent=(
                "Suter 2011, Vet Comp Oncol (PMID 21272320; FLT3 internal tandem duplication with FLT3 up-regulation in 2 of 7 dogs with acute lymphoblastic leukaemia and in the GL-1 line) plus the human FLT3-inhibitor class"
            ),
            requirement=(
                "killing the FLT3-ITD subclone without leaving the wild-type majority untouched"
            ),
            falsifier=(
                "no response in FLT3-ITD-positive canine leukaemia under a FLT3 inhibitor"
            ),
            milestone_name="flt3-inhibitor-canine-activity",
        ),
    )


def build_leukemia_translational_ledger():
    return build_aggressive_forward(
        disease="leukemia",
        arms=_arms(),
        report_tag="report-283",
        source_module="canine_onc.escape.the_leukemia_open_routes_have_aggressive_closure_paths",
    )


def leukemia_forward_paths() -> dict[str, object]:
    return build_leukemia_translational_ledger().forward_report()


def the_leukemia_paths_claim() -> Claim:
    r = leukemia_forward_paths()
    return Claim(
        name="the_leukemia_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (CHOP + L-asparaginase + HD-ara-C + intrathecal + imatinib "
            f"for CML + CCNU salvage), {len(r['closable_now'])} of leukemia's open routes are "
            f"CLOSABLE_NOW and {len(r['real_path'])} have REAL buildable paths (intrathecal protocol, "
            f"canine BCR-ABL TKI); none is SPECULATIVE at taxonomy tier. "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_leukemia_open_routes_have_aggressive_closure_paths::"
                "leukemia_forward_paths"
            ),
            note=(
                "derived from the registry leukemia decider plus ten named arms with cited real "
                "canine and human-lineage-equivalent precedents; buildable REAL_PATH arms are the "
                "canine intrathecal-cytarabine full protocol and imatinib-class TKI for BCR-ABL "
                "positive canine CML; taxonomy-tier bar/kill is modelled, not per-disease measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "leukemia"),
    )


def what_the_leukemia_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That every canine leukemia responds to CHOP. Acute lymphoid leukemia is relatively "
            "responsive; acute myeloid is substantially worse, and the subtype-specific prognostic "
            "detail is not resolved at the taxonomy tier here."
        ),
        (
            "That a canine CML intrathecal protocol has been delivered in dogs. It is REAL_PATH "
            "(buildable from human SoC and limited canine case series), not demonstrated outcome."
        ),
        (
            "That tumour lysis / cytopenias are handled. Supportive care covers independent risks "
            "(TLS, neutropenic sepsis, anaemia) that no kill margin addresses."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
