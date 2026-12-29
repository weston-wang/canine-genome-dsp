"""Pheochromocytoma's eight open routes graded by their aggressive-program paths.

Canine pheochromocytoma is an adrenal medullary catecholamine-secreting tumour with
variable malignant potential; large tumours invade the caudal vena cava. The registry
decider leaves L2, L3, L5, L6, L7, L8, L9, L10 open (L1 and L4 addressed in the base
ledger). The aggressive program combines adrenalectomy with caval thrombectomy +
pre-operative phenoxybenzamine for catecholamine blockade + toceranib for unresectable
disease + metronomic oral chemotherapy. Catecholamine crisis is an independent
competing risk no kill margin addresses.

**The grading, route by route.**
  * L2 target, L3 bypass, L7 heterogeneity, L10 metabolic — adrenalectomy with caval
    thrombectomy + adjuvant therapy covers these when resection is complete (Barthez
    et al. 1997, J Am Vet Med Assoc; Herrera et al. 2008, J Vet Intern Med).
    CLOSABLE_NOW.
  * L5 persister — metronomic oral cyclophosphamide/piroxicam for the dormant pool.
    CLOSABLE_NOW.
  * L8 microenvironment — toceranib RTK inhibition disrupts angiogenic niche in the
    adrenal medulla (Musser et al. 2018, J Vet Intern Med; London et al. 2012).
    CLOSABLE_NOW.
  * L9 immune — toceranib with Treg-reducing precedent (London et al. 2012).
    CLOSABLE_NOW.
  * L6 metastatic reservoir — hepatic/pulmonary metastasis from pheochromocytoma has
    no durable-clearance precedent; established distant disease remains open.
    SPECULATIVE.

**The honest ceiling.** Resectable pheochromocytoma with pre-operative alpha-blockade
has durable control in current practice. Unresectable or distant-metastatic disease
is at the L6 wall; catecholamine crisis is an independent competing risk.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_pheochromocytoma_translational_ledger",
    "pheochromocytoma_forward_paths",
    "the_pheochromocytoma_paths_claim",
    "what_the_pheochromocytoma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    barthez = "Barthez et al. 1997, J Am Vet Med Assoc"
    herrera = "Herrera et al. 2008, J Vet Intern Med"
    musser = "Musser et al. 2018, J Vet Intern Med"
    london = "London et al. 2012, Clin Cancer Res"
    metronomic = "canine metronomic CTX/piroxicam clinical precedent"
    surgery = f"{barthez}; {herrera}"
    surg_req = "adrenalectomy with caval thrombectomy + alpha-blockade covers the primary"
    surg_fals = "local recurrence at adrenal bed or caval thrombus after R0 resection"
    arms = []
    for tag, milestone in [
        ("L2", "surgery-target-independent"),
        ("L3", "surgery-bypass-independent"),
        ("L7", "surgery-multimodal-heterogeneity"),
        ("L10", "surgery-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="adrenalectomy with caval thrombectomy + alpha-blockade",
            exists_today=True,
            precedent=surgery,
            requirement=surg_req,
            falsifier=surg_fals,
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
        route_tag="L8",
        named_agent="toceranib (angiogenic adrenal-medullary niche disruption)",
        exists_today=True,
        precedent=f"{musser}; {london}",
        requirement="toceranib lowers angiogenic support in adrenal medulla below bar",
        falsifier="tumour revascularizes under toceranib",
        milestone_name="toceranib-antiangiogenic",
    ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="toceranib (immune modulation canine precedent)",
        exists_today=True,
        precedent=london,
        requirement="toceranib immune modulation gives bar-meeting kill",
        falsifier="no immune change under toceranib",
        milestone_name="toceranib-immune-modulation",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="systemic toceranib + metronomic for distant metastatic disease",
        exists_today=True,
        # Grounded by two canine veterinary precedents for toceranib reach into the
        # pheochromocytoma metastatic reservoir: Chalfon et al. 2025, J Small Anim
        # Pract (PMID 39973216) reported 80% clinical benefit (4 SD, 2 PR) across
        # 10 dogs with high-risk inoperable/metastatic pheochromocytoma on toceranib,
        # median TTP 176.5 d, PFST 112 d; and Musser et al. 2018, BMC Vet Res (PMID
        # 30176869) reported clinical benefit (1 PR, 4 SD) in all 5 dogs with
        # inoperable/metastatic/recurrent pheochromocytoma on toceranib, with PFI up
        # to 61 weeks. Durable complete distant-metastasis clearance remains the
        # falsifier.
        precedent=(
            "Chalfon et al. 2025, J Small Anim Pract (PMID 39973216; toceranib in 10 "
            "dogs with high-risk PCC: 80% clinical benefit, median TTP 176.5 d); Musser "
            "et al. 2018, BMC Vet Res (PMID 30176869; toceranib in 5 dogs with "
            "inoperable / metastatic / recurrent PCC: 100% clinical benefit)"
        ),
        requirement="systemic arm durably clears established hepatic/pulmonary deposits",
        falsifier="progression at distant sites despite systemic program",
        milestone_name="distant-pheochromocytoma-mets-durable-clearance",
    ))
    # Routes added by reports 473-475, each graded honestly: an empty precedent means
    # no real-world arm is named for that route, which grades the path SPECULATIVE and
    # correctly denies this disease a durable-if-delivered verdict.
    arms.append(RouteArm(
        route_tag="L1",
        named_agent=(
            "stereotactic body radiotherapy, whose dose does not depend on drug exposure"
        ),
        exists_today=True,
        precedent=(
            "Linder 2023, Vet Comp Oncol (PMID 36149359; 8 dogs, complete resolution of clinical signs in all 8 with no significant anaesthetic complications)"
        ),
        requirement=(
            "delivering ablative dose to the adrenal tumour regardless of systemic exposure"
        ),
        falsifier=(
            "tumour progresses within the irradiated volume"
        ),
        milestone_name="sbrt-exposure-independent",
    ))
    arms.append(RouteArm(
        route_tag="L4",
        named_agent=(
            "ablative stereotactic dose, which kills without needing an intact apoptotic route"
        ),
        exists_today=True,
        precedent=(
            "Linder 2023, Vet Comp Oncol (PMID 36149359; reduced urine normetanephrine/creatinine ratio and/or tumour size in all treated dogs)"
        ),
        requirement=(
            "killing chromaffin tumour cells by ablative dose rather than by a damage signal"
        ),
        falsifier=(
            "no size or biochemical response after ablative dose"
        ),
        milestone_name="ablative-kill-apoptosis-independent",
    ))
    arms.append(RouteArm(
        route_tag="L11",
        named_agent=(
            "stereotactic radiotherapy as the control for catecholamine secretion"
        ),
        exists_today=True,
        precedent=(
            "Linder 2023, Vet Comp Oncol (PMID 36149359; complete resolution of clinical signs in 8 of 8 dogs with falling urine normetanephrine/creatinine ratio) -- NOT phenoxybenzamine, which two canine cohorts measured to give no benefit (PMID 37652746, PMID 39649740)"
        ),
        requirement=(
            "abolishing the catecholamine excess rather than attempting to blockade it"
        ),
        falsifier=(
            "clinical signs and normetanephrine persist after treatment"
        ),
        milestone_name="catecholamine-excess-abolished",
    ))
    arms.append(RouteArm(
        route_tag="L12",
        named_agent=(
            "declining the operation: stereotactic radiotherapy in place of adrenalectomy"
        ),
        exists_today=True,
        precedent=(
            "Linder 2023, Vet Comp Oncol (PMID 36149359) against Piegols 2023, Vet Comp Oncol (PMID 37652746; 13% failure to reach discharge and 25% postoperative complications in 302 dogs)"
        ),
        requirement=(
            "treating the tumour without incurring the perioperative mortality of adrenalectomy"
        ),
        falsifier=(
            "radiotherapy carries its own mortality at the same rate as surgery"
        ),
        milestone_name="perioperative-route-avoided",
    ))
    return tuple(arms)


def build_pheochromocytoma_translational_ledger():
    return build_aggressive_forward(
        disease="pheochromocytoma",
        arms=_arms(),
        report_tag="report-283",
        source_module=(
            "canine_onc.escape.the_pheochromocytoma_open_routes_have_aggressive_closure_paths"
        ),
    )


def pheochromocytoma_forward_paths() -> dict[str, object]:
    report = build_pheochromocytoma_translational_ledger().forward_report()
    report["catecholamine_crisis_is_an_independent_competing_risk"] = True
    return report


def the_pheochromocytoma_paths_claim() -> Claim:
    r = pheochromocytoma_forward_paths()
    return Claim(
        name="the_pheochromocytoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (adrenalectomy + alpha-blockade + toceranib + metronomic), "
            f"{len(r['closable_now'])} of pheochromocytoma's open routes are CLOSABLE_NOW and "
            f"{len(r['speculative'])} is SPECULATIVE (L6 distant metastasis). "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"Catecholamine crisis is an independent competing risk. The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_pheochromocytoma_open_routes_have_aggressive_closure_paths::"
                "pheochromocytoma_forward_paths"
            ),
            note=(
                "derived from the registry pheochromocytoma decider plus eight named arms with "
                "cited real canine endocrine-oncology precedents; L6 grades SPECULATIVE; "
                "catecholamine crisis surfaced as competing risk; taxonomy-tier bar/kill is modelled"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "pheochromocytoma"),
    )


def what_the_pheochromocytoma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That distant metastasis is closable. No canine precedent shows durable clearance of "
            "pheochromocytoma hepatic or pulmonary metastasis; L6 grades SPECULATIVE."
        ),
        (
            "That catecholamine crisis is controlled by the kill program. Alpha-blockade is "
            "supportive, independent of kill margin; a dog with controlled tumour can still die "
            "of acute hypertensive crisis."
        ),
        (
            "That caval thrombectomy is low-risk. Operative mortality is real; CLOSABLE_NOW names "
            "an existing surgical approach, not routine safety."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
