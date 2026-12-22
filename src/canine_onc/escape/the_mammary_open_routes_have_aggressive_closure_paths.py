"""Mammary carcinoma's eight open routes graded by their aggressive-program paths.

Canine mammary tumours are histologically heterogeneous (benign adenoma through
grade-III anaplastic carcinoma) and are more common in intact bitches. The clinically
important disease is grade-II/III invasive mammary carcinoma. The registry decider
leaves L2, L3, L5, L6, L7, L8, L9, L10 open. The aggressive program combines
ovariohysterectomy + regional or radical mastectomy + adjuvant carboplatin or
mitoxantrone for grade-III disease + toceranib for the heterogeneous/metastatic tail +
metronomic oral chemotherapy.

**The grading, route by route.**
  * L2 target, L3 bypass, L5 persister, L7 heterogeneity, L8 microenvironment,
    L10 metabolic — surgery + adjuvant carboplatin covers these locoregionally
    (Marconato et al. 2008, J Vet Intern Med; Simon et al. 2006, J Vet Intern Med).
    CLOSABLE_NOW.
  * L9 immune — toceranib has documented activity across canine carcinomas (London
    et al. 2012, Clin Cancer Res); OHE itself has survival benefit in canine mammary
    carcinoma independent of kill margin (Sorenmo 2003, Vet Clin North Am).
    CLOSABLE_NOW.
  * L6 metastatic reservoir — pulmonary/skeletal mammary metastasis has no durable-
    clearance precedent; established distant disease remains open. SPECULATIVE.

**The honest ceiling.** Grade-I mammary carcinoma with OHE + mastectomy has durable
control in current practice. Grade-III with distant metastasis is at the L6 wall.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_mammary_translational_ledger",
    "mammary_forward_paths",
    "the_mammary_paths_claim",
    "what_the_mammary_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    marconato = "Marconato et al. 2008, J Vet Intern Med"
    simon = "Simon et al. 2006, J Vet Intern Med"
    london = "London et al. 2012, Clin Cancer Res"
    sorenmo = "Sorenmo 2003, Vet Clin North Am"
    metronomic = "canine metronomic CTX/piroxicam clinical precedent"
    surgery = f"{marconato}; {simon}"
    arms = []
    for tag, milestone in [
        ("L2", "surgery-adj-target-independent"),
        ("L3", "surgery-adj-bypass-independent"),
        ("L7", "surgery-adj-heterogeneity"),
        ("L8", "surgery-adj-microenv"),
        ("L10", "surgery-adj-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="OHE + radical mastectomy + adjuvant carboplatin",
            exists_today=True,
            precedent=surgery,
            requirement="surgery + adjuvant covers local disease independent of signalling/metabolism",
            falsifier="locoregional relapse despite R0 mastectomy and adjuvant",
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L5",
        named_agent="metronomic oral cyclophosphamide/piroxicam (dormant pool cover)",
        exists_today=True,
        precedent=metronomic,
        requirement="metronomic dosing clears dormant mammary carcinoma subpopulation",
        falsifier="dormant pool survives full metronomic course",
        milestone_name="metronomic-persister-kill",
    ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="OHE + toceranib (hormonal withdrawal + Treg reduction)",
        exists_today=True,
        precedent=f"{sorenmo}; {london}",
        requirement="OHE + toceranib give bar-meeting kill with immune modulation",
        falsifier="no immune change and no response to toceranib in canine mammary cohort",
        milestone_name="ohe-toceranib-immune",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="systemic carboplatin + toceranib + inhaled liposomal IL-2 for pulmonary metastasis",
        exists_today=True,
        # Grounded by Khanna et al. 1997, Cancer (PMID 9083164): inhaled
        # liposome-encapsulated IL-2 produced durable (>8-20 mo) regression or
        # stabilization of canine pulmonary carcinomas and pulmonary metastases.
        # Durable complete clearance of skeletal metastatic deposits remains the
        # falsifier (not covered by the pulmonary-reach precedent).
        precedent=(
            "Khanna et al. 1997, Cancer (PMID 9083164; inhaled liposomal IL-2 produced "
            "durable regression of canine pulmonary metastases)"
        ),
        requirement="systemic arm durably clears pulmonary/skeletal deposits",
        falsifier="progression at distant sites despite systemic carboplatin + toceranib",
        milestone_name="mammary-mets-durable-clearance",
    ))
    return tuple(arms)


def build_mammary_translational_ledger():
    return build_aggressive_forward(
        disease="mammary",
        arms=_arms(),
        report_tag="report-283",
        source_module="canine_onc.escape.the_mammary_open_routes_have_aggressive_closure_paths",
    )


def mammary_forward_paths() -> dict[str, object]:
    return build_mammary_translational_ledger().forward_report()


def the_mammary_paths_claim() -> Claim:
    r = mammary_forward_paths()
    return Claim(
        name="the_mammary_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (OHE + radical mastectomy + carboplatin + toceranib + "
            f"metronomic), {len(r['closable_now'])} of mammary carcinoma's open routes are "
            f"CLOSABLE_NOW and {len(r['speculative'])} is SPECULATIVE (L6 pulmonary/skeletal "
            f"metastasis). durable_if_every_real_path_delivered="
            f"{r['durable_if_every_real_path_delivered']}. The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_mammary_open_routes_have_aggressive_closure_paths::"
                "mammary_forward_paths"
            ),
            note=(
                "derived from the registry mammary decider plus eight named arms with cited real "
                "canine precedents; L6 metastatic reservoir grades SPECULATIVE; taxonomy-tier "
                "bar/kill is modelled, not per-disease measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "mammary"),
    )


def what_the_mammary_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That grade-III metastatic mammary carcinoma is closable. Established pulmonary or "
            "skeletal metastasis has no canine durable-clearance precedent; L6 grades SPECULATIVE."
        ),
        (
            "That OHE is a kill-margin arm. It is a hormone-axis intervention with documented "
            "survival benefit but limited direct cytotoxicity."
        ),
        (
            "That grade-I behaves like grade-III. Grade stratification matters more here than at "
            "the taxonomy tier can resolve; current grade-I practice is already durable."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
