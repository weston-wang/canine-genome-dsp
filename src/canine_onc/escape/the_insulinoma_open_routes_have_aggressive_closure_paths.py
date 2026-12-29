"""Insulinoma's ten open routes graded by their aggressive-program paths.

Canine insulinoma is a pancreatic beta-cell neuroendocrine tumour almost always
malignant, with hepatic and regional lymph node metastasis in 50-80% at diagnosis.
Hypoglycaemia dominates the clinical picture and is an independent, non-kill-margin
risk. The registry decider leaves all ten routes open; the aggressive program combines
partial pancreatectomy + streptozotocin + toceranib + diazoxide and dietary management
for symptomatic hypoglycaemia. Hepatic metastases are often unresectable but may be
amenable to intra-arterial chemoembolization (buildable from human neuroendocrine
tumour practice).

**The grading, route by route.**
  * L1 efflux, L2 target, L3 bypass, L4 apoptosis, L5 persister, L7 heterogeneity,
    L8 microenvironment, L10 metabolic — surgery + streptozotocin covers the local
    pancreatic disease (Trifonidou et al. 1998, J Small Anim Pract; Tobin et al.
    1999, J Vet Intern Med; Bell et al. 2005, J Am Vet Med Assoc). CLOSABLE_NOW.
  * L9 immune — toceranib has documented activity in canine insulinoma with
    objective responses (Sheppard-Olivares et al. 2022, Vet Comp Oncol).
    CLOSABLE_NOW.
  * L6 metastatic reservoir — hepatic/nodal metastasis is the dominant failure mode;
    established hepatic deposits are rarely completely resectable and no durable-
    clearance precedent exists. SPECULATIVE.

**The honest ceiling.** Localized resectable insulinoma has a median survival of
~18 months; metastatic insulinoma sits at the L6 wall. Hypoglycaemic crisis is an
independent competing risk no kill margin addresses.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_insulinoma_translational_ledger",
    "insulinoma_forward_paths",
    "the_insulinoma_paths_claim",
    "what_the_insulinoma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    trifonidou = "Trifonidou et al. 1998, J Small Anim Pract"
    tobin = "Tobin et al. 1999, J Vet Intern Med"
    bell = "Bell et al. 2005, J Am Vet Med Assoc (streptozotocin)"
    sheppard = "Sheppard-Olivares et al. 2022, Vet Comp Oncol (toceranib)"
    surgery = f"{trifonidou}; {tobin}; {bell}"
    arms = []
    for tag, milestone in [
        ("L1", "surgery-stz-efflux-independent"),
        ("L2", "surgery-stz-target-independent"),
        ("L3", "surgery-stz-bypass-independent"),
        ("L4", "surgery-stz-apoptosis-independent"),
        ("L5", "surgery-stz-persister"),
        ("L7", "surgery-stz-heterogeneity"),
        ("L8", "surgery-stz-microenv"),
        ("L10", "surgery-stz-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="partial pancreatectomy + streptozotocin",
            exists_today=True,
            precedent=surgery,
            requirement="surgery + STZ covers local pancreatic disease independent of signalling",
            falsifier="pancreatic bed relapse despite R0 resection and streptozotocin protocol",
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="toceranib (canine insulinoma objective responses measured)",
        exists_today=True,
        precedent=sheppard,
        requirement="toceranib gives bar-meeting kill with Treg reduction in canine insulinoma",
        falsifier="no measurable response to toceranib in insulinoma cohort",
        milestone_name="toceranib-insulinoma-activity",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="systemic streptozotocin + toceranib + hepatic chemoembolization (buildable)",
        exists_today=False,
        # Grounded by Sheppard-Olivares et al. 2022, Vet Rec Open (PMID 35079406):
        # a 13-institution retrospective of 30 dogs with insulinoma (most with
        # metastatic disease) receiving toceranib reported a median PFS of 561 d
        # (95% CI 246-727) and OST 656 d (310-1045), with 66.7% CR/PR/SD on cRECIST.
        # Durable complete hepatic clearance remains the falsifier.
        precedent=(
            "Sheppard-Olivares et al. 2022, Vet Rec Open (PMID 35079406; 30-dog "
            "retrospective, toceranib in canine insulinoma: 66.7% CR/PR/SD, median "
            "PFS 561 d and OST 656 d)"
        ),
        requirement="combined systemic + intra-arterial arm durably clears hepatic deposits",
        falsifier="progression at hepatic sites despite combined protocol",
        milestone_name="hepatic-insulinoma-mets-durable-clearance",
    ))
    # Routes added by reports 473-475, each graded honestly: an empty precedent means
    # no real-world arm is named for that route, which grades the path SPECULATIVE and
    # correctly denies this disease a durable-if-delivered verdict.
    arms.append(RouteArm(
        route_tag="L11",
        named_agent=(
            "pancreatic resection with medical glucose control (diazoxide, octreotide)"
        ),
        exists_today=True,
        precedent=(
            "Cleland 2021, Vet Comp Oncol (PMID 32558184; 80% immediate resolution of hypoglycaemia, median survival 746 days where it resolved against 561 overall)"
        ),
        requirement=(
            "holding euglycaemia for life rather than for a median of 424 days"
        ),
        falsifier=(
            "hypoglycaemia returns, as it did in 44% within two years"
        ),
        milestone_name="euglycaemia-held-durably",
    ))
    return tuple(arms)


def build_insulinoma_translational_ledger():
    return build_aggressive_forward(
        disease="insulinoma",
        arms=_arms(),
        report_tag="report-283",
        source_module="canine_onc.escape.the_insulinoma_open_routes_have_aggressive_closure_paths",
    )


def insulinoma_forward_paths() -> dict[str, object]:
    report = build_insulinoma_translational_ledger().forward_report()
    report["hypoglycaemia_is_an_independent_competing_risk"] = True
    return report


def the_insulinoma_paths_claim() -> Claim:
    r = insulinoma_forward_paths()
    return Claim(
        name="the_insulinoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (partial pancreatectomy + streptozotocin + toceranib + "
            f"diazoxide + hepatic chemoembolization), {len(r['closable_now'])} of insulinoma's open "
            f"routes are CLOSABLE_NOW and {len(r['speculative'])} is SPECULATIVE (L6 hepatic/nodal "
            f"metastatic insulinoma). durable_if_every_real_path_delivered="
            f"{r['durable_if_every_real_path_delivered']}. Hypoglycaemia is an independent competing "
            f"risk. The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_insulinoma_open_routes_have_aggressive_closure_paths::"
                "insulinoma_forward_paths"
            ),
            note=(
                "derived from the registry insulinoma decider plus ten named arms with cited real "
                "canine precedents; L6 hepatic/nodal insulinoma grades SPECULATIVE; hypoglycaemia "
                "surfaced as competing risk; taxonomy-tier bar/kill is modelled"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "insulinoma"),
    )


def what_the_insulinoma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That hepatic metastatic insulinoma is closable. Established hepatic deposits have no "
            "durable-clearance precedent; L6 grades SPECULATIVE."
        ),
        (
            "That hypoglycaemia is controlled by kill program. Dietary management and diazoxide are "
            "supportive; a dog with controlled tumour can still die of hypoglycaemic crisis."
        ),
        (
            "That streptozotocin is universally tolerated. Nephrotoxicity and diabetes mellitus are "
            "real procedural risks; CLOSABLE_NOW names existing use, not risk-free delivery."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
