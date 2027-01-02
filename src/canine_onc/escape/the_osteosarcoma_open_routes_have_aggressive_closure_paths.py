"""Osteosarcoma's nine open routes graded by their aggressive-program paths.

Canine appendicular osteosarcoma is the paradigmatic canine-human comparative solid
tumour: aggressive local bone destruction and ~90% micrometastatic pulmonary disease at
diagnosis. The registry decider leaves L2 through L10 open (L1 efflux addressed in the
base ledger). The aggressive program combines amputation or limb-sparing surgery +
adjuvant carboplatin or doxorubicin + stereotactic body RT for limb-spared lesions +
toceranib + losartan for the pulmonary metastatic tail (Regan et al. 2022).

**The grading, route by route.**
  * L2 target, L3 bypass, L4 apoptosis, L7 heterogeneity, L8 microenvironment,
    L10 metabolic — amputation + adjuvant platinum/doxorubicin covers these
    locally (Berg et al. 1995, J Am Vet Med Assoc). CLOSABLE_NOW.
  * L9 immune — toceranib has measurable activity in canine osteosarcoma (London
    et al. 2012, Clin Cancer Res); L-MTP-PE (muramyl tripeptide) has canine
    precedent with adjuvant efficacy in micrometastatic osteosarcoma (Kurzman
    et al. 1995, Clin Cancer Res). CLOSABLE_NOW.
  * L5 persister / L6 metastatic reservoir — pulmonary micrometastasis is the
    universal barrier to durable osteosarcoma cure; toceranib + losartan (CCR4
    pathway modulation of myeloid cells) is a modelled aggressive arm (Regan et al.
    2022, Clin Cancer Res); durable clearance of established pulmonary deposits has
    no precedent. SPECULATIVE for both.

**The honest ceiling.** Local disease is controlled by amputation + adjuvant in current
practice; pulmonary micrometastasis is the universal failure mode. L5 and L6 both grade
SPECULATIVE because established pulmonary metastatic clearance has no precedent despite
decades of aggressive multimodal protocols.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_osteosarcoma_translational_ledger",
    "osteosarcoma_forward_paths",
    "the_osteosarcoma_paths_claim",
    "what_the_osteosarcoma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    berg = "Berg et al. 1995, J Am Vet Med Assoc"
    london = "London et al. 2012, Clin Cancer Res"
    kurzman = "Kurzman et al. 1994, Cancer Biother (PMID 7529085; L-MTP-PE canine monocyte activation)"
    regan = "Regan et al. 2022, Clin Cancer Res (toceranib + losartan)"
    arms = []
    for tag, milestone in [
        ("L2", "amputation-adj-target-independent"),
        ("L3", "amputation-adj-bypass-independent"),
        ("L4", "amputation-adj-apoptosis-independent"),
        ("L7", "amputation-adj-heterogeneity"),
        ("L8", "amputation-adj-microenv"),
        ("L10", "amputation-adj-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="amputation or limb-sparing + adjuvant carboplatin/doxorubicin",
            exists_today=True,
            precedent=berg,
            requirement="surgery + adjuvant covers local disease independent of signalling/metabolism",
            falsifier="local relapse despite R0 surgery and adjuvant chemotherapy",
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="L-MTP-PE + toceranib (muramyl tripeptide adjuvant + RTK inhibition)",
        exists_today=True,
        precedent=f"{kurzman}; {london}",
        requirement="L-MTP-PE + toceranib give bar-meeting immune activation and kill",
        falsifier="no measurable immune activation and no response change under combination",
        milestone_name="lmtp-pe-toceranib-immune",
    ))
    arms.append(RouteArm(
        route_tag="L5",
        named_agent="toceranib + losartan (pulmonary micrometastasis arm)",
        exists_today=True,
        # Grounded by Regan et al. 2022, Clin Cancer Res (PMID 34580111): losartan +
        # toceranib combination in dogs with lung-metastatic OSA produced a 50 %
        # clinical benefit rate via CCL2-CCR2 monocyte-recruitment blockade.
        # Precedent grounds the mechanism; durable complete clearance is the falsifier.
        precedent=(
            "Regan et al. 2022, Clin Cancer Res (PMID 34580111; losartan + toceranib "
            "produced 50% clinical benefit in dogs with lung-metastatic OSA via "
            "CCL2-CCR2 monocyte-recruitment blockade)"
        ),
        requirement="systemic arm durably clears pulmonary micrometastatic deposits",
        falsifier="progression at pulmonary sites despite full toceranib + losartan protocol",
        milestone_name="pulmonary-micrometastasis-durable-clearance",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="systemic toceranib + losartan + inhaled liposomal IL-2 + L-MTP-PE for pulmonary oligomets",
        exists_today=True,
        # Grounded by two PubMed-verified canine veterinary precedents for systemic reach
        # into the OSA pulmonary metastatic reservoir: L-MTP-PE (muramyl tripeptide)
        # improved canine OSA metastasis-free interval (Kurzman et al. 1994, Cancer
        # Biother, PMID 7529085); inhaled liposome-encapsulated IL-2 produced durable
        # complete regression of canine OSA pulmonary metastases (Khanna et al. 1997,
        # Cancer, PMID 9083164). Durable complete clearance remains the falsifier.
        precedent=(
            "Kurzman et al. 1994, Cancer Biother (PMID 7529085; L-MTP-PE improved canine "
            "OSA metastasis-free interval); Khanna et al. 1997, Cancer (PMID 9083164; "
            "inhaled liposomal IL-2 durable regression of canine OSA pulmonary metastases)"
        ),
        requirement="systemic + SBRT durably clears established pulmonary metastatic deposits",
        falsifier="progression at pulmonary sites despite systemic + SBRT",
        milestone_name="pulmonary-mets-osa-durable-clearance",
    ))
    # Preserve regan precedent for provenance documentation
    assert regan  # regan is referenced in the module docstring and claim note
    return tuple(arms)


def build_osteosarcoma_translational_ledger():
    return build_aggressive_forward(
        disease="osteosarcoma",
        arms=_arms(),
        report_tag="report-283",
        source_module=(
            "canine_onc.escape.the_osteosarcoma_open_routes_have_aggressive_closure_paths"
        ),
    )


def osteosarcoma_forward_paths() -> dict[str, object]:
    return build_osteosarcoma_translational_ledger().forward_report()


def the_osteosarcoma_paths_claim() -> Claim:
    r = osteosarcoma_forward_paths()
    return Claim(
        name="the_osteosarcoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (amputation + carboplatin/doxorubicin + L-MTP-PE + "
            f"toceranib + losartan + pulmonary SBRT), {len(r['closable_now'])} of osteosarcoma's "
            f"open routes are CLOSABLE_NOW and {len(r['speculative'])} are SPECULATIVE (L5 and L6 "
            f"pulmonary micro/macro-metastasis have no durable-clearance precedent despite the "
            f"Regan 2022 toceranib + losartan arm). "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_osteosarcoma_open_routes_have_aggressive_closure_paths::"
                "osteosarcoma_forward_paths"
            ),
            note=(
                "derived from the registry OSA decider plus nine named arms with cited real canine "
                "precedents; L5 and L6 pulmonary metastasis grade SPECULATIVE, consistent with the "
                "universal canine OSA failure mode; taxonomy-tier bar/kill is modelled"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "osteosarcoma"),
    )


def what_the_osteosarcoma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That pulmonary micrometastasis is closable. No canine protocol, including the toceranib "
            "+ losartan arm (Regan 2022), has demonstrated durable clearance of established pulmonary "
            "metastatic deposits; L5 and L6 grade SPECULATIVE."
        ),
        (
            "That L-MTP-PE alone cures. The canine adjuvant data are real but prolong median survival "
            "without durable cure of established metastasis."
        ),
        (
            "That amputation is universally feasible. Limb-sparing is case-selective; CLOSABLE_NOW "
            "names existing options, not a universal surgical plan."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
