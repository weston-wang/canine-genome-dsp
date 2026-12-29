"""Pulmonary carcinoma's eight open routes graded by their aggressive-program paths.

Canine primary pulmonary carcinoma is often a solitary mass amenable to lobectomy with
hilar lymph node sampling; prognosis depends on tumour-node status and histologic grade.
The registry decider leaves L2, L3, L5, L6, L7, L8, L9, L10 open (L1 efflux and L4
apoptosis already closed in the base ledger). The aggressive program combines lung
lobectomy + adjuvant vinorelbine or carboplatin + toceranib for the metastatic tail +
stereotactic body radiation for unresectable or oligometastatic disease.

**The grading, route by route.**
  * L2 target, L3 bypass, L7 heterogeneity, L10 metabolic — surgery + adjuvant
    chemotherapy covers these (Polton et al. 2008, J Vet Intern Med; Poirier et al.
    2004, J Vet Intern Med). CLOSABLE_NOW.
  * L5 persister — metronomic oral chemotherapy covers the dormant pool (metronomic
    cyclophosphamide/piroxicam, canine precedent). CLOSABLE_NOW.
  * L8 microenvironment — toceranib (RTK inhibition disrupts angiogenic niche; London
    et al. 2012). CLOSABLE_NOW.
  * L9 immune — toceranib has Treg-reducing precedent in canine cancer (London et al.
    2012). CLOSABLE_NOW.
  * L6 metastatic reservoir — contralateral pulmonary metastasis has no durable-
    clearance precedent in dogs; SBRT to oligometastases buys time but has not been
    shown to clear established multifocal disease. SPECULATIVE.

**The honest ceiling.** Resectable solitary pulmonary carcinoma is durably controlled
by surgery + adjuvant. Multifocal/metastatic disease sits at the L6 wall:
``durable_if_every_real_path_delivered`` is False, for the same honest reason as the
other solid tumours with established distant metastasis.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_pulmonary_carcinoma_translational_ledger",
    "pulmonary_carcinoma_forward_paths",
    "the_pulmonary_carcinoma_paths_claim",
    "what_the_pulmonary_carcinoma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    polton = "Polton et al. 2008, J Vet Intern Med"
    poirier = "Poirier et al. 2004, J Vet Intern Med"
    london = "London et al. 2012, Clin Cancer Res"
    metronomic = "canine metronomic CTX/piroxicam clinical precedent"
    return (
        RouteArm(
            route_tag="L2",
            named_agent="lung lobectomy + adjuvant vinorelbine (surgery is target-independent)",
            exists_today=True,
            precedent=f"{polton}; {poirier}",
            requirement="surgery + adjuvant removes/kills target-independent",
            falsifier="in-lobe or hilar-node relapse despite R0 lobectomy and adjuvant",
            milestone_name="lobectomy-adjuvant-target-independent",
        ),
        RouteArm(
            route_tag="L3",
            named_agent="lobectomy + vinorelbine (bypass-independent cytotoxic kill)",
            exists_today=True,
            precedent=f"{polton}; {poirier}",
            requirement="chemotherapy kills regardless of bypass signalling",
            falsifier="bypass-signalling clone expands post-surgery and chemo",
            milestone_name="chemo-bypass-independent",
        ),
        RouteArm(
            route_tag="L5",
            named_agent="metronomic oral cyclophosphamide/piroxicam for the dormant pool",
            exists_today=True,
            precedent=metronomic,
            requirement="metronomic dosing clears dormant/persister subpopulation",
            falsifier="dormant pool survives full metronomic course",
            milestone_name="metronomic-persister-kill",
        ),
        RouteArm(
            route_tag="L6",
            named_agent="SBRT to oligometastases + systemic vinorelbine + inhaled liposomal IL-2",
            exists_today=True,
            # Grounded by Khanna et al. 1997, Cancer (PMID 9083164): inhaled
            # liposome-encapsulated IL-2 produced durable (>8-20 mo) stabilization or
            # regression of canine primary lung carcinoma and pulmonary metastases.
            # Durable complete multifocal clearance remains the falsifier.
            precedent=(
                "Khanna et al. 1997, Cancer (PMID 9083164; inhaled liposomal IL-2 "
                "produced durable stabilization / regression of canine primary lung "
                "carcinoma and pulmonary metastases)"
            ),
            requirement="SBRT + systemic durably clears multifocal pulmonary metastasis",
            falsifier="progression at non-irradiated lung lobes despite systemic therapy",
            milestone_name="multifocal-pulmonary-mets-durable-clearance",
        ),
        RouteArm(
            route_tag="L7",
            named_agent="lobectomy + vinorelbine + metronomic (orthogonal mechanisms)",
            exists_today=True,
            precedent=f"{poirier}; {metronomic}",
            requirement="multimodal kill covers heterogeneous resistant subclones",
            falsifier="cross-resistant dominant clone through all modalities",
            milestone_name="multimodal-heterogeneity",
        ),
        RouteArm(
            route_tag="L8",
            named_agent="toceranib (RTK inhibition disrupts angiogenic lung niche)",
            exists_today=True,
            precedent=london,
            requirement="toceranib reduces angiogenic support below the bar",
            falsifier="tumour revascularizes under toceranib",
            milestone_name="toceranib-antiangiogenic",
        ),
        RouteArm(
            route_tag="L9",
            named_agent="toceranib (Treg reduction, immune modulation canine precedent)",
            exists_today=True,
            precedent=london,
            requirement="toceranib immune modulation gives bar-meeting kill",
            falsifier="no immune change under toceranib",
            milestone_name="toceranib-immune-modulation",
        ),
        RouteArm(
            route_tag="L10",
            named_agent="vinorelbine + lobectomy (metabolism-indifferent cytotoxic + resection)",
            exists_today=True,
            precedent=poirier,
            requirement="cytotoxic + resection kill independent of metabolic state",
            falsifier="metabolically plastic clone survives full chemo-surgery arm",
            milestone_name="chemo-metabolism-independent",
        ),
        # Routes added by reports 473-475. An empty precedent grades the path
        # SPECULATIVE, which correctly denies a durable-if-delivered verdict.
        RouteArm(
            route_tag="L1",
            named_agent=(
                "lung lobectomy, whose effect does not depend on systemic drug exposure"
            ),
            exists_today=True,
            precedent=(
                "Treggiari 2025, Vet Comp Oncol (PMID 40281651; 89 dogs, in which neither adjuvant chemotherapy nor margin completeness influenced survival)"
            ),
            requirement=(
                "removing the tumour rather than exposing it to a drug"
            ),
            falsifier=(
                "recurrence within the resected lobe"
            ),
            milestone_name="lobectomy-exposure-independent",
        ),
        RouteArm(
            route_tag="L4",
            named_agent=(
                "surgical removal, which does not require an intact apoptotic route"
            ),
            exists_today=True,
            precedent=(
                "Treggiari 2025, Vet Comp Oncol (PMID 40281651) and the thoracoscopic series (PMID 36168280)"
            ),
            requirement=(
                "killing by excision rather than by a damage signal the cell can refuse"
            ),
            falsifier=(
                "disease persists in the resected field"
            ),
            milestone_name="excision-apoptosis-independent",
        ),
        RouteArm(
            route_tag="L11",
            named_agent=(
                "resection of the cytokine-secreting primary to abolish the paraneoplastic syndrome"
            ),
            exists_today=True,
            precedent=(
                "Sánchez 2021, Vet Clin Pathol (PMID 34935301; a cytokine-secreting canine pulmonary carcinoma with the paraneoplastic syndrome resolving on removal of the source)"
            ),
            requirement=(
                "abolishing the paraneoplastic leukocytosis and fever by removing their source"
            ),
            falsifier=(
                "the syndrome persists after the primary is resected"
            ),
            milestone_name="paraneoplastic-source-removed",
        ),
    )


def build_pulmonary_carcinoma_translational_ledger():
    return build_aggressive_forward(
        disease="pulmonary_carcinoma",
        arms=_arms(),
        report_tag="report-283",
        source_module=(
            "canine_onc.escape.the_pulmonary_carcinoma_open_routes_have_aggressive_closure_paths"
        ),
    )


def pulmonary_carcinoma_forward_paths() -> dict[str, object]:
    return build_pulmonary_carcinoma_translational_ledger().forward_report()


def the_pulmonary_carcinoma_paths_claim() -> Claim:
    r = pulmonary_carcinoma_forward_paths()
    return Claim(
        name="the_pulmonary_carcinoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (lobectomy + vinorelbine + metronomic + toceranib + "
            f"SBRT for oligomets), {len(r['closable_now'])} of pulmonary carcinoma's open routes are "
            f"CLOSABLE_NOW and {len(r['speculative'])} is SPECULATIVE (L6 established multifocal "
            f"pulmonary metastasis has no durable-clearance precedent). "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_pulmonary_carcinoma_open_routes_have_aggressive_closure_paths::"
                "pulmonary_carcinoma_forward_paths"
            ),
            note=(
                "derived from the registry pulmonary carcinoma decider plus eight named arms with "
                "cited real canine precedents; L6 is ungrounded and grades SPECULATIVE; taxonomy-tier "
                "bar/kill is modelled, not per-disease measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "pulmonary_carcinoma"),
    )


def what_the_pulmonary_carcinoma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That multifocal pulmonary metastasis is closable. No canine precedent shows durable "
            "clearance of established multifocal pulmonary deposits; L6 grades SPECULATIVE."
        ),
        (
            "That solitary nodules on CT are always resectable. Hilar involvement and pre-operative "
            "cardiopulmonary status constrain what lobectomy can achieve."
        ),
        (
            "That vinorelbine is universally tolerated. Neutropenia and peripheral toxicity bound "
            "cumulative dose; the CLOSABLE_NOW grade names existence, not tolerance-free delivery."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
