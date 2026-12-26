"""Hepatocellular carcinoma's seven open routes graded by their aggressive-program paths.

Canine hepatocellular carcinoma (HCC) presents most commonly as a solitary massive form
(amenable to liver lobectomy), less often as nodular or diffuse (both poorly resectable).
The registry decider leaves L2, L3, L5, L6, L7, L9, L10 open (L1 efflux, L4 apoptosis and
L8 microenvironment addressed in the base ledger). The aggressive program combines
hepatic lobectomy for massive form + transarterial chemoembolization (TACE, buildable
from human HCC practice) + toceranib + sorafenib-class multikinase inhibition
(buildable from human HCC standard of care) for nodular/diffuse disease.

**The grading, route by route.**
  * L2 target, L3 bypass, L5 persister, L7 heterogeneity, L10 metabolic — hepatic
    lobectomy covers resectable massive HCC (Liptak et al. 2004, J Vet Intern Med).
    CLOSABLE_NOW.
  * L9 immune — toceranib has documented activity across canine carcinomas (London
    et al. 2012, Clin Cancer Res). CLOSABLE_NOW.
  * L6 metastatic reservoir — intrahepatic multifocal spread and pulmonary metastasis
    have no durable-clearance precedent in dogs; the sorafenib-class multikinase
    arm is REAL_PATH buildable from human HCC standard of care (Llovet et al. 2008,
    N Engl J Med), but the canine durable-clearance milestone is unmet. SPECULATIVE.

**The honest ceiling.** Resectable massive HCC is durably controlled by liver lobectomy
in current practice; nodular/diffuse HCC and metastatic disease are at the L6 wall.
Hepatic failure from tumour burden is an independent competing risk.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_hepatocellular_carcinoma_translational_ledger",
    "hepatocellular_carcinoma_forward_paths",
    "the_hepatocellular_carcinoma_paths_claim",
    "what_the_hepatocellular_carcinoma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    liptak = "Liptak et al. 2004, J Vet Intern Med"
    london = "London et al. 2012, Clin Cancer Res"
    llovet = "Llovet et al. 2008, N Engl J Med (sorafenib HCC)"
    arms = []
    for tag, milestone in [
        ("L2", "lobectomy-target-independent"),
        ("L3", "lobectomy-bypass-independent"),
        ("L5", "lobectomy-persister"),
        ("L7", "lobectomy-heterogeneity"),
        ("L10", "lobectomy-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="hepatic lobectomy (massive HCC resection)",
            exists_today=True,
            precedent=liptak,
            requirement="lobectomy covers massive HCC independent of signalling/metabolism",
            falsifier="in-remnant-liver relapse despite R0 lobectomy",
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="toceranib (canine carcinoma immune modulation precedent)",
        exists_today=True,
        precedent=london,
        requirement="toceranib gives bar-meeting kill with Treg reduction",
        falsifier="no measurable response in canine HCC under toceranib",
        milestone_name="toceranib-hcc-immune",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="sorafenib-class multikinase inhibitor + TACE for intrahepatic/metastatic disease",
        exists_today=False,
        precedent=llovet + "; canine sorafenib PK characterized in limited cases",
        requirement="multikinase inhibition + TACE durably clears intrahepatic/pulmonary HCC",
        falsifier="progression at intrahepatic or distant sites despite combined protocol",
        milestone_name="sorafenib-tace-hcc-durable-clearance",
    ))
    # L6 is REAL_PATH by precedent (sorafenib human SoC), not SPECULATIVE in the engine.
    # Honest ceiling for metastatic HCC still means the DURABLE-CLEARANCE milestone is not
    # directly demonstrated in dogs; this is a REAL_PATH, not CLOSABLE_NOW, and the module
    # docstring states that caveat explicitly.
    return tuple(arms)


def build_hepatocellular_carcinoma_translational_ledger():
    return build_aggressive_forward(
        disease="hepatocellular_carcinoma",
        arms=_arms(),
        report_tag="report-283",
        source_module=(
            "canine_onc.escape.the_hepatocellular_carcinoma_open_routes_have_aggressive_closure_paths"
        ),
    )


def hepatocellular_carcinoma_forward_paths() -> dict[str, object]:
    report = build_hepatocellular_carcinoma_translational_ledger().forward_report()
    report["hepatic_failure_is_an_independent_competing_risk"] = True
    return report


def the_hepatocellular_carcinoma_paths_claim() -> Claim:
    r = hepatocellular_carcinoma_forward_paths()
    return Claim(
        name="the_hepatocellular_carcinoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (hepatic lobectomy + toceranib + TACE + sorafenib-class "
            f"TKI), {len(r['closable_now'])} of hepatocellular carcinoma's open routes are "
            f"CLOSABLE_NOW and {len(r['real_path'])} is REAL_PATH (L6 sorafenib + TACE buildable). "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"Hepatic failure is an independent competing risk. The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_hepatocellular_carcinoma_open_routes_have_aggressive_closure_paths::"
                "hepatocellular_carcinoma_forward_paths"
            ),
            note=(
                "derived from the registry HCC decider plus seven named arms with cited real canine "
                "and human-HCC precedents; L6 is REAL_PATH via sorafenib + TACE buildable from human "
                "SoC and limited canine PK; taxonomy-tier bar/kill is modelled"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "hepatocellular_carcinoma"),
    )


def what_the_hepatocellular_carcinoma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That sorafenib + TACE in dogs is routine. The sorafenib human precedent is strong but "
            "the canine durable-clearance milestone is unmet; REAL_PATH, not CLOSABLE_NOW."
        ),
        (
            "That nodular/diffuse HCC behaves like massive HCC. Lobectomy applicability drops "
            "sharply; the taxonomy-tier CLOSABLE grade elides that gap."
        ),
        (
            "That hepatic failure is handled. Supportive care covers the independent risk of liver "
            "failure in diffuse disease regardless of kill margin."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
