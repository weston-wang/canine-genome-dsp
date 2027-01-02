"""Nasal carcinoma's ten open routes graded by their aggressive-program paths.

Canine nasal carcinoma is predominantly locoregional (sinonasal cavity with cribriform
plate at risk) with a long natural history and relatively late distant metastasis. The
registry decider leaves all ten routes open; the aggressive program combines definitive
intensity-modulated radiation (IMRT) or stereotactic body radiation (SBRT) as the
central arm + carboplatin or toceranib as a radiation sensitizer + hypofractionated
re-irradiation for in-field relapse.

**The grading, route by route.**
  * L1 efflux, L2 target, L3 bypass, L4 apoptosis, L5 persister, L7 heterogeneity,
    L8 microenvironment, L10 metabolic — definitive IMRT kills tumour cells
    independently of signalling, apoptosis, or metabolic state (LaDue et al. 2001,
    Vet Radiol Ultrasound; Adams et al. 2009, Vet Radiol Ultrasound). CLOSABLE_NOW.
  * L9 immune — toceranib has measured activity in canine nasal carcinoma; the
    immune-modulatory component is from the broader toceranib canine evidence base
    (London et al. 2012, Clin Cancer Res). CLOSABLE_NOW.
  * L6 sanctuary / cribriform plate CNS extension — tumours with cribriform lysis
    reach the CNS compartment, where RT alone leaves a residual. An intrathecal or
    convection-enhanced-delivery boost is buildable from human cribriform-involving
    sinonasal practice; canine CED precedent is limited (Dickinson et al. 2008,
    Clin Cancer Res). REAL_PATH.

**The honest ceiling.** Localized nasal carcinoma without cribriform lysis is durably
controlled by definitive RT in current practice. Cribriform-involved cases need the
additional REAL_PATH arm. All routes have an existing or buildable bar-meeting arm;
``durable_if_every_real_path_delivered`` is TRUE at taxonomy tier. The registry
verdict stays OPEN.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_nasal_carcinoma_translational_ledger",
    "nasal_carcinoma_forward_paths",
    "the_nasal_carcinoma_paths_claim",
    "what_the_nasal_carcinoma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    ladue = "LaDue et al. 2001, Vet Radiol Ultrasound; Adams et al. 2009, Vet Radiol Ultrasound"
    london = "London et al. 2012, Clin Cancer Res"
    ced = "Dickinson et al. 2008, Clin Cancer Res (canine CNS convection-enhanced delivery)"
    rt_requirement = (
        "RT at definitive dose kills above bar independent of signalling, driver, apoptosis or "
        "metabolic state"
    )
    rt_falsifier = "in-field progression despite definitive-dose IMRT/SBRT"
    arms = []
    for tag, milestone in [
        ("L1", "rt-efflux-independent"),
        ("L2", "rt-target-independent"),
        ("L3", "rt-bypass-independent"),
        ("L4", "rt-apoptosis-independent"),
        ("L5", "rt-persister-kill"),
        ("L7", "rt-multimodal-heterogeneity"),
        ("L8", "rt-microenvironment-ablation"),
        ("L10", "rt-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="definitive IMRT/SBRT (sinonasal cavity, bar-meeting dose)",
            exists_today=True,
            precedent=ladue,
            requirement=rt_requirement,
            falsifier=rt_falsifier,
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="toceranib + RT (RTK inhibition with immune modulation)",
        exists_today=True,
        precedent=london,
        requirement="toceranib + RT gives bar-meeting kill with immune modulation evidence",
        falsifier="no immune infiltration change and in-field progression under toceranib + RT",
        milestone_name="toceranib-rt-immune",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="definitive RT + intrathecal/convection-enhanced boost for cribriform-involved cases",
        exists_today=False,
        precedent=ced,
        requirement="systemic-reach boost durably controls CNS reservoir in cribriform-involved cases",
        falsifier="leptomeningeal relapse despite boosted protocol",
        milestone_name="cribriform-ced-boost",
    ))
    # Routes added by reports 473-475, each graded honestly: an empty precedent means
    # no real-world arm is named for that route, which grades the path SPECULATIVE and
    # correctly denies this disease a durable-if-delivered verdict.
    arms.append(RouteArm(
        route_tag="L11",
        named_agent=(
            "mid-treatment FLT positron-emission tomography to read residual tumour "
            "proliferation, separating surviving tumour from radiation effect before the "
            "re-treatment decision"
        ),
        exists_today=False,
        precedent=(
            "In 22 dogs with spontaneous sinonasal tumours treated with accelerated "
            "hypofractionated radiotherapy, mid-treatment FLT SUVmax predicted poor outcome "
            "(P=.006) as did mid-treatment FLT SUVmean (P=.018) and tumour volume (P=.011), and "
            "the best two-variable model combined high mid-treatment FLT SUVmax (P=.022) with a "
            "large FLT response from pre-treatment (P=.041). The negative result is as useful: "
            "neither FDG PET nor Cu-ATSM PET predicted outcome (PMID:25752393), so the cheap "
            "substitute does not work."
        ),
        requirement=(
            "telling surviving proliferating tumour from radiation injury at a point when the "
            "treatment can still be changed, rather than after the dog has been re-irradiated for "
            "a mass that was already dead"
        ),
        falsifier=(
            "FLT uptake in irradiated nasal tissue reflects reparative proliferation rather than "
            "tumour, so the tracer cannot separate the two causes it was chosen to separate"
        ),

        milestone_name="reirradiation-harm-reduced",
    ))
    return tuple(arms)


def build_nasal_carcinoma_translational_ledger():
    return build_aggressive_forward(
        disease="nasal_carcinoma",
        arms=_arms(),
        report_tag="report-283",
        source_module=(
            "canine_onc.escape.the_nasal_carcinoma_open_routes_have_aggressive_closure_paths"
        ),
    )


def nasal_carcinoma_forward_paths() -> dict[str, object]:
    return build_nasal_carcinoma_translational_ledger().forward_report()


def the_nasal_carcinoma_paths_claim() -> Claim:
    r = nasal_carcinoma_forward_paths()
    return Claim(
        name="the_nasal_carcinoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (definitive IMRT/SBRT + toceranib + CED boost for "
            f"cribriform cases), {len(r['closable_now'])} of nasal carcinoma's open routes are "
            f"CLOSABLE_NOW and {len(r['real_path'])} is REAL_PATH (cribriform-involved L6 CED "
            f"protocol); none is SPECULATIVE. "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_nasal_carcinoma_open_routes_have_aggressive_closure_paths::"
                "nasal_carcinoma_forward_paths"
            ),
            note=(
                "derived from the registry nasal carcinoma decider plus ten named arms with cited "
                "real canine radiation-oncology precedents; L6 cribriform CED is REAL_PATH buildable; "
                "taxonomy-tier bar/kill is modelled, not per-disease measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "nasal_carcinoma"),
    )


def what_the_nasal_carcinoma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That RT is costless. Definitive IMRT/SBRT has an oral-mucosal and ocular toxicity "
            "budget; the CLOSABLE_NOW grade names an existing arm, not a tolerance-free therapy."
        ),
        (
            "That CED delivery to the cribriform region is routine in dogs. It is REAL_PATH built "
            "from limited canine CED precedent plus human sinonasal practice; not demonstrated."
        ),
        (
            "That late distant metastasis is covered. Pulmonary metastasis in advanced nasal "
            "carcinoma is uncommon but real; this program covers the locoregional disease it names."
        ),
        (
            "That FLT PET is available. The 22-dog canine series establishes that mid-treatment "
            "FLT predicts outcome where FDG and Cu-ATSM do not (PMID:25752393); it does not "
            "establish that an FLT tracer is obtainable at a clinic treating a nasal carcinoma."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
