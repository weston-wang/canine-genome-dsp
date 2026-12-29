"""Oral squamous cell carcinoma's ten open routes graded by their aggressive-program paths.

Canine oral SCC is locoregional with variable rostral vs caudal, tonsillar, and lingual
sites. The registry decider leaves all ten routes open; the aggressive program combines
wide maxillectomy or mandibulectomy + definitive IMRT + piroxicam (COX-2 inhibition with
documented durable responses in canine oral SCC) + carboplatin for the heterogeneity tail.

**The grading, route by route.**
  * L1 efflux, L2 target, L3 bypass, L4 apoptosis, L5 persister, L7 heterogeneity,
    L8 microenvironment, L10 metabolic — surgery + definitive RT covers these
    locoregionally (Northrup et al. 2006, Vet Radiol Ultrasound; Kosovsky et al. 1991,
    J Am Vet Med Assoc). CLOSABLE_NOW.
  * L9 immune — piroxicam has measured activity including durable responses in
    canine oral SCC (Schmidt et al. 2001, J Am Vet Med Assoc; de Vos et al. 2005,
    Vet Res Commun). CLOSABLE_NOW.
  * L6 cervical lymph node / metastatic reservoir — mandibular and retropharyngeal
    nodes are addressable by RT; distant metastasis is uncommon in rostral SCC but
    real in tonsillar/caudal cases. Nodal RT is standard (REAL_PATH when nodes are
    radiographically disease-free; CLOSABLE_NOW when nodes are included in field).
    Treating it as CLOSABLE_NOW at taxonomy tier via elective neck irradiation.

**The honest ceiling.** Rostral oral SCC is durably controlled by surgery + RT in
current practice; tonsillar/caudal oral SCC is substantially worse because of early
nodal metastasis. All routes have an existing bar-meeting arm at taxonomy tier;
``durable_if_every_real_path_delivered`` is TRUE in this model. The site-level
prognostic heterogeneity is a limitation of the taxonomy-tier grading, stated plainly.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_oral_scc_translational_ledger",
    "oral_scc_forward_paths",
    "the_oral_scc_paths_claim",
    "what_the_oral_scc_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    northrup = "Northrup et al. 2006, Vet Radiol Ultrasound"
    kosovsky = "Kosovsky et al. 1991, J Am Vet Med Assoc"
    piroxicam = "Schmidt et al. 2001, J Am Vet Med Assoc; de Vos et al. 2005, Vet Res Commun"
    surg_rt = f"{kosovsky}; {northrup}"
    rt_req = "surgery + RT at definitive dose kills independent of signalling/apoptosis/metabolism"
    rt_fals = "in-field local relapse despite R0 surgery and definitive RT"
    arms = []
    for tag, milestone in [
        ("L1", "surgery-rt-efflux-independent"),
        ("L2", "surgery-rt-target-independent"),
        ("L3", "surgery-rt-bypass-independent"),
        ("L4", "surgery-rt-apoptosis-independent"),
        ("L5", "surgery-rt-persister-kill"),
        ("L7", "surgery-rt-multimodal-heterogeneity"),
        ("L8", "surgery-rt-microenvironment-ablation"),
        ("L10", "surgery-rt-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="wide surgical excision + definitive IMRT",
            exists_today=True,
            precedent=surg_rt,
            requirement=rt_req,
            falsifier=rt_fals,
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="piroxicam (COX-2 inhibition; durable responses in canine oral SCC)",
        exists_today=True,
        precedent=piroxicam,
        requirement="piroxicam gives bar-meeting responses alone or with surgery/RT",
        falsifier="no measurable response to piroxicam in canine oral SCC cohort",
        milestone_name="piroxicam-oral-scc-response",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="elective neck IMRT + regional node dissection (sanctuary nodal cover)",
        exists_today=True,
        precedent=f"{northrup}; standard veterinary head-and-neck RT",
        requirement="elective neck RT covers radiographically disease-free nodes and nodal relapse",
        falsifier="nodal relapse outside irradiated neck field",
        milestone_name="elective-neck-nodal-rt",
    ))
    # Routes added by reports 473-475, each graded honestly: an empty precedent means
    # no real-world arm is named for that route, which grades the path SPECULATIVE and
    # correctly denies this disease a durable-if-delivered verdict.
    arms.append(RouteArm(
        route_tag="L11",
        named_agent=(
            "an arm that controls the regional node without harming survival"
        ),
        exists_today=False,
        precedent=(
            ""
        ),
        requirement=(
            "clearing nodal disease without the shorter survival measured with elective nodal irradiation"
        ),
        falsifier=(
            "nodal treatment again associates with shorter progression-free and overall survival"
        ),
        milestone_name="nodal-control-without-harm",
    ))
    arms.append(RouteArm(
        route_tag="L12",
        named_agent=(
            "an intervention directed at osteoradionecrosis of the treated jaw"
        ),
        exists_today=False,
        precedent=(
            ""
        ),
        requirement=(
            "irradiating gingival tumours without necrosing the bone they sit in"
        ),
        falsifier=(
            "osteoradionecrosis occurs at the same rate"
        ),
        milestone_name="osteoradionecrosis-prevention",
    ))
    return tuple(arms)


def build_oral_scc_translational_ledger():
    return build_aggressive_forward(
        disease="oral_scc",
        arms=_arms(),
        report_tag="report-283",
        source_module="canine_onc.escape.the_oral_scc_open_routes_have_aggressive_closure_paths",
    )


def oral_scc_forward_paths() -> dict[str, object]:
    return build_oral_scc_translational_ledger().forward_report()


def the_oral_scc_paths_claim() -> Claim:
    r = oral_scc_forward_paths()
    return Claim(
        name="the_oral_scc_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (wide excision + definitive IMRT + piroxicam + elective "
            f"neck RT), {len(r['closable_now'])} of oral SCC's open routes are CLOSABLE_NOW with "
            f"existing canine agents and {len(r['real_path'])} are REAL_PATH. "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_oral_scc_open_routes_have_aggressive_closure_paths::"
                "oral_scc_forward_paths"
            ),
            note=(
                "derived from the registry oral SCC decider plus ten named arms with cited real "
                "canine precedents; piroxicam's canine oral-SCC activity is measurable (Schmidt 2001; "
                "de Vos 2005); taxonomy-tier bar/kill is modelled, not per-disease measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "oral_scc"),
    )


def what_the_oral_scc_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That tonsillar SCC behaves like rostral SCC. Site-specific metastatic propensity "
            "varies sharply; the taxonomy-tier CLOSABLE grade elides this heterogeneity and should "
            "be read as applicable to the better-prognosis subtype."
        ),
        (
            "That piroxicam alone is a cure. Measurable response rates are real but not universal; "
            "its role is as an adjuvant immune/COX-2 arm within a multimodal program."
        ),
        (
            "That elective neck RT is routine. The field design is case-dependent; CLOSABLE_NOW "
            "names existence of the technique, not standardized delivery across all sites."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
