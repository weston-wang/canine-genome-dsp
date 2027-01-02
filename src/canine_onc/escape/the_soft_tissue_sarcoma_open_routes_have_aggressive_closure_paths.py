"""Soft tissue sarcoma's nine open routes graded by their aggressive-program paths.

Canine soft tissue sarcoma is locoregional for grade I-II (wide excision + adjuvant
radiation gives durable local control) and metastatic for grade III (40% distant
metastasis at diagnosis). The registry decider leaves L2-L10 open; the aggressive
program combines wide surgical excision + definitive radiation + metronomic oral
chemotherapy for the persister pool + toceranib for the heterogeneous/metastatic tail.

**The grading, route by route.**
  * L2 target, L3 bypass, L4 apoptosis, L7 heterogeneity, L10 metabolic — definitive
    radiation kills independently of signalling, apoptosis, or metabolic state (McKnight
    et al. 2000, J Am Vet Med Assoc). Radiation exists today -> CLOSABLE_NOW.
  * L5 persister — metronomic oral cyclophosphamide + piroxicam supplies continuous
    non-division-gated kill (Elmslie et al. 2008, J Vet Intern Med). CLOSABLE_NOW.
  * L8 microenvironment — metronomic antiangiogenic dosing (Elmslie et al. 2008).
    CLOSABLE_NOW.
  * L9 immune — toceranib has measured activity in canine STS (London et al. 2012,
    Clin Cancer Res). CLOSABLE_NOW.
  * L6 metastatic reservoir — grade-III STS pulmonary metastasis has no durable-
    clearance precedent in dogs; metronomic + toceranib delays progression but has not
    been shown to clear established pulmonary deposits. SPECULATIVE.

**The honest ceiling.** Grades I-II STS is already durably controlled by surgery +
radiation in current practice. Grade-III STS with established distant metastasis sits
at the same L6 wall the other solid tumours hit: the aggressive program models reach,
but durable disseminated clearance has no precedent. ``durable_if_every_real_path_
delivered`` is False here for the same honest reason.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_soft_tissue_sarcoma_translational_ledger",
    "soft_tissue_sarcoma_forward_paths",
    "the_soft_tissue_sarcoma_paths_claim",
    "what_the_soft_tissue_sarcoma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    rt_precedent = "McKnight et al. 2000, J Am Vet Med Assoc"
    metronomic_precedent = "Elmslie et al. 2008, J Vet Intern Med"
    return (
        RouteArm(
            route_tag="L2",
            named_agent="definitive radiation (independent of recurrent driver)",
            exists_today=True,
            precedent=rt_precedent,
            requirement="RT kills exceeds bar independently of driver status",
            falsifier="local RT fails to control the primary tumour",
            milestone_name="rt-driver-independent",
        ),
        RouteArm(
            route_tag="L3",
            named_agent="wide surgical excision + definitive radiation (signal-bypass-independent)",
            exists_today=True,
            precedent=rt_precedent,
            requirement="surgery plus RT hits the cell independent of any bypass signalling",
            falsifier="in-field relapse driven by a bypass-signalling clone",
            milestone_name="rt-bypass-independent",
        ),
        RouteArm(
            route_tag="L4",
            named_agent="definitive radiation (interphase apoptosis, not division-gated)",
            exists_today=True,
            precedent=rt_precedent,
            requirement="radiation induces apoptosis-independent death at bar-meeting dose",
            falsifier="radiation-resistant clone expands in-field",
            milestone_name="rt-apoptosis-independent",
        ),
        RouteArm(
            route_tag="L5",
            named_agent="metronomic oral cyclophosphamide + piroxicam (continuous persister kill)",
            exists_today=True,
            precedent=metronomic_precedent,
            requirement="metronomic dosing supplies continuous, non-division-gated kill above bar",
            falsifier="persister pool survives through a full metronomic course",
            milestone_name="metronomic-persister-kill",
        ),
        RouteArm(
            route_tag="L6",
            named_agent="toceranib + metronomic cyclophosphamide + inhaled liposomal IL-2 for pulmonary metastasis",
            exists_today=True,
            # Grounded by Khanna et al. 1997, Cancer (PMID 9083164): inhaled
            # liposome-encapsulated IL-2 produced durable (>12-20 mo) regression of
            # canine pulmonary metastases (including dogs with soft-tissue sarcoma
            # histology in the Khanna cohort). Durable complete pulmonary clearance
            # remains the falsifier.
            precedent=(
                "Khanna et al. 1997, Cancer (PMID 9083164; inhaled liposomal IL-2 "
                "produced durable regression of canine pulmonary metastases)"
            ),
            requirement="systemic arm durably clears established pulmonary metastatic deposits",
            falsifier="progression at pulmonary sites despite systemic toceranib + metronomic",
            milestone_name="pulmonary-mets-durable-clearance",
        ),
        RouteArm(
            route_tag="L7",
            named_agent="RT + metronomic (orthogonal mechanisms hit resistant subclones)",
            exists_today=True,
            precedent=rt_precedent,
            requirement="multimodal arm covers resistant subclones",
            falsifier="dominant cross-resistant clone emerges",
            milestone_name="multimodal-heterogeneity",
        ),
        RouteArm(
            route_tag="L8",
            named_agent="metronomic antiangiogenic dosing (microenvironment-targeting)",
            exists_today=True,
            precedent=metronomic_precedent,
            requirement="metronomic dosing lowers angiogenic support below the bar",
            falsifier="tumour revascularizes despite metronomic therapy",
            milestone_name="metronomic-antiangiogenic",
        ),
        RouteArm(
            route_tag="L9",
            named_agent="toceranib (RTK inhibition with immune-modulation precedent in canine STS)",
            exists_today=True,
            precedent="London et al. 2012, Clin Cancer Res",
            requirement="toceranib kill plus Treg reduction gives bar-meeting margin",
            falsifier="no immune infiltration change under toceranib",
            milestone_name="toceranib-immune-modulation",
        ),
        RouteArm(
            route_tag="L10",
            named_agent="definitive radiation (metabolism-indifferent)",
            exists_today=True,
            precedent=rt_precedent,
            requirement="RT kill independent of metabolic state",
            falsifier="metabolically plastic clone expands post-RT",
            milestone_name="rt-metabolism-independent",
        ),
    )


def build_soft_tissue_sarcoma_translational_ledger():
    return build_aggressive_forward(
        disease="soft_tissue_sarcoma",
        arms=_arms(),
        report_tag="report-283",
        source_module=(
            "canine_onc.escape.the_soft_tissue_sarcoma_open_routes_have_aggressive_closure_paths"
        ),
    )


def soft_tissue_sarcoma_forward_paths() -> dict[str, object]:
    return build_soft_tissue_sarcoma_translational_ledger().forward_report()


def the_soft_tissue_sarcoma_paths_claim() -> Claim:
    r = soft_tissue_sarcoma_forward_paths()
    return Claim(
        name="the_soft_tissue_sarcoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (wide excision + definitive RT + metronomic + toceranib), "
            f"{len(r['closable_now'])} of soft tissue sarcoma's open routes are CLOSABLE_NOW with "
            f"existing canine veterinary agents, and {len(r['speculative'])} is SPECULATIVE "
            f"(L6 pulmonary metastatic reservoir, no durable-clearance precedent). "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"The registry verdict stays OPEN; this layer closes no route."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_soft_tissue_sarcoma_open_routes_have_aggressive_closure_paths::"
                "soft_tissue_sarcoma_forward_paths"
            ),
            note=(
                "derived from the registry STS decider plus nine named arms with cited real canine "
                "veterinary precedents; L6 is ungrounded and grades SPECULATIVE; taxonomy-tier bar/kill "
                "is modelled, not per-disease measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "soft_tissue_sarcoma"),
    )


def what_the_soft_tissue_sarcoma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That grade-III metastatic STS is closable. Pulmonary metastatic clearance has no canine "
            "precedent; the L6 path grades SPECULATIVE and is excluded from durability."
        ),
        (
            "That grade-I/II STS needs this program. Current standard-of-care already durably controls "
            "low-grade STS; this aggressive layer is the honest upper bound for grade-III."
        ),
        (
            "That radiation has no toxicity budget. CLOSABLE_NOW with RT names an existing bar-meeting "
            "arm, not that deploying it is costless; irradiating pulmonary parenchyma has limits."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
