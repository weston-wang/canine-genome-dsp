"""Gastric/intestinal carcinoma's ten open routes graded by their aggressive-program paths.

Canine gastric adenocarcinoma is usually diffusely infiltrative with poor prognosis;
intestinal (small bowel and colorectal) adenocarcinoma is more often focal and
resectable. The registry decider leaves all ten routes open; the aggressive program
combines full-thickness intestinal resection with mesenteric lymphadenectomy +
gastrectomy for resectable gastric disease + adjuvant carboplatin or 5-fluorouracil
+ toceranib for the metastatic tail + metronomic oral chemotherapy.

**The grading, route by route.**
  * L1 efflux, L2 target, L3 bypass, L4 apoptosis, L5 persister, L7 heterogeneity,
    L8 microenvironment, L10 metabolic — surgical resection + adjuvant covers these
    locoregionally (Rissetto et al. 2011, J Am Anim Hosp Assoc; Patnaik et al. 1977,
    Vet Pathol). CLOSABLE_NOW.
  * L9 immune — toceranib has documented activity across canine carcinomas and
    inhibits Treg-mediated suppression (London et al. 2012, Clin Cancer Res).
    CLOSABLE_NOW.
  * L6 metastatic reservoir — peritoneal carcinomatosis, mesenteric node involvement
    and hepatic/pulmonary spread have no durable-clearance precedent in dogs.
    SPECULATIVE.

**The honest ceiling.** Resectable focal intestinal adenocarcinoma has durable control
in current practice. Diffusely infiltrative gastric adenocarcinoma and advanced
carcinomatosis are at the L6 wall.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_gastric_intestinal_carcinoma_translational_ledger",
    "gastric_intestinal_carcinoma_forward_paths",
    "the_gastric_intestinal_carcinoma_paths_claim",
    "what_the_gastric_intestinal_carcinoma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    rissetto = "Rissetto et al. 2011, J Am Anim Hosp Assoc"
    patnaik = "Patnaik et al. 1977, Vet Pathol"
    london = "London et al. 2012, Clin Cancer Res"
    metronomic = "canine metronomic CTX/piroxicam clinical precedent"
    surgery = f"{rissetto}; {patnaik}"
    surg_req = "resection + lymphadenectomy + adjuvant covers tumour independent of driver"
    surg_fals = "locoregional relapse despite R0 resection and adjuvant"
    arms = []
    for tag, milestone in [
        ("L1", "surgery-adj-efflux-independent"),
        ("L2", "surgery-adj-target-independent"),
        ("L3", "surgery-adj-bypass-independent"),
        ("L4", "surgery-adj-apoptosis-independent"),
        ("L7", "surgery-adj-multimodal-heterogeneity"),
        ("L8", "surgery-adj-microenvironment"),
        ("L10", "surgery-adj-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="full-thickness resection + mesenteric lymphadenectomy + adjuvant carboplatin/5-FU",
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
        route_tag="L9",
        named_agent="toceranib (Treg reduction, canine carcinoma immune modulation)",
        exists_today=True,
        precedent=london,
        requirement="toceranib immune modulation gives bar-meeting kill",
        falsifier="no immune infiltration change under toceranib",
        milestone_name="toceranib-immune-modulation",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="systemic toceranib + intraperitoneal chemotherapy for carcinomatosis",
        exists_today=False,
        # Grounded by Charney et al. 2005, Vet Comp Oncol (PMID 19754772): a canine
        # retrospective of intracavitary mitoxantrone and/or carboplatin in 12 dogs
        # with carcinomatosis, sarcomatosis, or mesothelioma (with or without
        # effusion) extended MST from 25 d (untreated) to 332 d (treated, P<0.0001),
        # establishing an IC chemotherapy precedent for canine peritoneal / cavity
        # reservoir reach. Durable complete carcinomatosis clearance remains the
        # falsifier.
        precedent=(
            "Charney et al. 2005, Vet Comp Oncol (PMID 19754772; intracavitary "
            "mitoxantrone + carboplatin in canine carcinomatosis / sarcomatosis / "
            "mesothelioma extended MST 25 d -> 332 d, P<0.0001)"
        ),
        requirement="systemic + intraperitoneal durably clears peritoneal/distant reservoir",
        falsifier="progression at peritoneal/distant sites despite combined protocol",
        milestone_name="carcinomatosis-durable-clearance",
    ))
    # Routes added by reports 473-475, each graded honestly: an empty precedent means
    # no real-world arm is named for that route, which grades the path SPECULATIVE and
    # correctly denies this disease a durable-if-delivered verdict.
    arms.append(RouteArm(
        route_tag="L11",
        named_agent=(
            "endoscopic surveillance of at-risk dogs before signs appear"
        ),
        exists_today=True,
        precedent=(
            "Hugen 2021, J Vet Intern Med (PMID 33563310; endoscopic and histological survey in which mucosal atrophy was NOT associated with carcinoma, P = 1)"
        ),
        requirement=(
            "detecting carcinoma while it is still resectable"
        ),
        falsifier=(
            "surveillance finds disease no earlier than clinical signs do"
        ),
        milestone_name="pre-symptomatic-endoscopic-detection",
    ))
    arms.append(RouteArm(
        route_tag="L12",
        named_agent=(
            "pedigree and genotype screening in the affected breeds"
        ),
        exists_today=True,
        precedent=(
            "Thomsen 2025, Canine Med Genet (PMID 39852893; heritability of gastric carcinoma estimated at 0.53 in Belgian Shepherd dogs)"
        ),
        requirement=(
            "lowering incidence in the at-risk lines rather than treating the tumour"
        ),
        falsifier=(
            "incidence is unchanged in screened lines"
        ),
        milestone_name="germline-risk-reduction",
    ))
    return tuple(arms)


def build_gastric_intestinal_carcinoma_translational_ledger():
    return build_aggressive_forward(
        disease="gastric_intestinal_carcinoma",
        arms=_arms(),
        report_tag="report-283",
        source_module=(
            "canine_onc.escape.the_gastric_intestinal_carcinoma_open_routes_have_aggressive_closure_paths"
        ),
    )


def gastric_intestinal_carcinoma_forward_paths() -> dict[str, object]:
    return build_gastric_intestinal_carcinoma_translational_ledger().forward_report()


def the_gastric_intestinal_carcinoma_paths_claim() -> Claim:
    r = gastric_intestinal_carcinoma_forward_paths()
    return Claim(
        name="the_gastric_intestinal_carcinoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (resection + mesenteric lymphadenectomy + carboplatin/"
            f"5-FU + toceranib + metronomic), {len(r['closable_now'])} of gastric/intestinal "
            f"carcinoma's open routes are CLOSABLE_NOW and {len(r['speculative'])} is SPECULATIVE "
            f"(L6 peritoneal carcinomatosis / distant metastasis). "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_gastric_intestinal_carcinoma_open_routes_have_aggressive_closure_paths::"
                "gastric_intestinal_carcinoma_forward_paths"
            ),
            note=(
                "derived from the registry GI carcinoma decider plus ten named arms with cited real "
                "canine precedents; L6 peritoneal carcinomatosis grades SPECULATIVE; taxonomy-tier "
                "bar/kill is modelled, not per-disease measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "gastric_intestinal_carcinoma"),
    )


def what_the_gastric_intestinal_carcinoma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That peritoneal carcinomatosis is closable. No canine precedent shows durable clearance "
            "of established carcinomatosis; L6 grades SPECULATIVE."
        ),
        (
            "That diffuse gastric adenocarcinoma behaves like focal intestinal. The taxonomy-tier "
            "grade elides the gastric-vs-intestinal prognostic gap and should be read as applicable "
            "to the resectable focal case with the gastric gap acknowledged."
        ),
        (
            "That intraperitoneal chemotherapy is routine in dogs. Buildable from human HIPEC "
            "precedent; delivery protocols for dogs are not standardized."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
