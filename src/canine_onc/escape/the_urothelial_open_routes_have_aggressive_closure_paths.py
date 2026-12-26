"""Urothelial carcinoma's ten open routes graded by their aggressive-program paths.

Canine urothelial carcinoma (transitional cell carcinoma, TCC) is most commonly
trigonal bladder-neck invasive with urethral involvement and a strong tendency to
regional iliac lymph node and pulmonary metastasis. The registry decider leaves all
ten routes open; the aggressive program combines piroxicam + vinblastine or
mitoxantrone + toceranib + definitive radiation to the pelvic field + urinary diversion
or stenting for obstruction. Urinary tract obstruction is an independent competing risk.

**The grading, route by route.**
  * L1 efflux, L2 target, L3 bypass, L4 apoptosis, L5 persister, L7 heterogeneity,
    L8 microenvironment, L10 metabolic — piroxicam + vinblastine or mitoxantrone has
    documented measurable responses in canine TCC (Knapp et al. 1994, J Am Vet Med
    Assoc; Henry et al. 2003, Clin Cancer Res; Arnold et al. 2011, J Vet Intern Med).
    CLOSABLE_NOW.
  * L9 immune — piroxicam COX-2 inhibition with immune-modulatory effects has
    measurable canine TCC activity (Mohammed et al. 2002, Cancer Res; Knapp et al.
    1994). CLOSABLE_NOW.
  * L6 metastatic reservoir — iliac lymph node and pulmonary metastasis are common
    in advanced canine TCC and have no durable-clearance precedent. Pelvic RT covers
    the regional node field; distant metastatic clearance is unestablished.
    SPECULATIVE.

**The honest ceiling.** Non-invasive or non-metastatic canine TCC has useful control
with piroxicam-based protocols. Trigonal invasive TCC with iliac or pulmonary
metastasis sits at the L6 wall. Urinary obstruction is an independent competing risk.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_urothelial_translational_ledger",
    "the_urothelial_paths_claim",
    "urothelial_forward_paths",
    "what_the_urothelial_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    knapp94 = "Knapp et al. 1994, J Am Vet Med Assoc"
    henry = "Henry et al. 2003, Clin Cancer Res"
    arnold = "Arnold et al. 2011, J Vet Intern Med"
    mohammed = "Mohammed et al. 2002, Cancer Res"
    chemo = f"{knapp94}; {henry}; {arnold}"
    arms = []
    for tag, milestone in [
        ("L1", "piroxicam-chemo-efflux"),
        ("L2", "piroxicam-chemo-target"),
        ("L3", "piroxicam-chemo-bypass"),
        ("L4", "piroxicam-chemo-apoptosis"),
        ("L5", "piroxicam-chemo-persister"),
        ("L7", "piroxicam-chemo-heterogeneity"),
        ("L8", "piroxicam-chemo-microenv"),
        ("L10", "piroxicam-chemo-metabolism"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="piroxicam + vinblastine or mitoxantrone (canine TCC multimodal arm)",
            exists_today=True,
            precedent=chemo,
            requirement="piroxicam-based chemo gives bar-meeting kill locoregionally",
            falsifier="TCC progression despite full piroxicam + vinblastine/mitoxantrone protocol",
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="piroxicam (COX-2 immune modulation, measurable canine TCC activity)",
        exists_today=True,
        precedent=f"{mohammed}; {knapp94}",
        requirement="piroxicam gives bar-meeting responses with immune-modulatory component",
        falsifier="no measurable response to piroxicam in canine TCC cohort",
        milestone_name="piroxicam-immune-modulation",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="pelvic RT + systemic mitoxantrone + piroxicam for iliac/pulmonary metastasis",
        exists_today=True,
        # Grounded by Henry et al. 2003, Clin Cancer Res (PMID 12576466): canine
        # invasive TCC treated with mitoxantrone + piroxicam achieved a 35% objective
        # response rate including dogs with iliac node metastasis and prolonged median
        # survival time to 291 d vs 181 d on piroxicam alone. Durable complete
        # iliac/pulmonary clearance remains the falsifier.
        precedent=(
            "Henry et al. 2003, Clin Cancer Res (PMID 12576466; mitoxantrone + piroxicam "
            "produced 35% ORR including dogs with iliac node metastasis and prolonged "
            "canine TCC median survival from 181 to 291 days)"
        ),
        requirement="systemic + pelvic RT durably clears iliac node and pulmonary deposits",
        falsifier="progression at iliac or pulmonary sites despite systemic + RT",
        milestone_name="iliac-pulmonary-tcc-mets-durable-clearance",
    ))
    return tuple(arms)


def build_urothelial_translational_ledger():
    return build_aggressive_forward(
        disease="urothelial",
        arms=_arms(),
        report_tag="report-283",
        source_module="canine_onc.escape.the_urothelial_open_routes_have_aggressive_closure_paths",
    )


def urothelial_forward_paths() -> dict[str, object]:
    report = build_urothelial_translational_ledger().forward_report()
    report["urinary_obstruction_is_an_independent_competing_risk"] = True
    return report


def the_urothelial_paths_claim() -> Claim:
    r = urothelial_forward_paths()
    return Claim(
        name="the_urothelial_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (piroxicam + vinblastine/mitoxantrone + toceranib + "
            f"pelvic RT + urinary diversion), {len(r['closable_now'])} of urothelial carcinoma's "
            f"open routes are CLOSABLE_NOW and {len(r['speculative'])} is SPECULATIVE (L6 "
            f"iliac/pulmonary metastasis). durable_if_every_real_path_delivered="
            f"{r['durable_if_every_real_path_delivered']}. Urinary obstruction is an independent "
            f"competing risk. The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_urothelial_open_routes_have_aggressive_closure_paths::"
                "urothelial_forward_paths"
            ),
            note=(
                "derived from the registry TCC decider plus ten named arms with cited real canine "
                "precedents; L6 established metastasis grades SPECULATIVE; urinary obstruction "
                "surfaced as competing risk; taxonomy-tier bar/kill is modelled"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "urothelial"),
    )


def what_the_urothelial_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That trigonal invasive TCC is closable. Established iliac or pulmonary metastasis has "
            "no canine durable-clearance precedent; L6 grades SPECULATIVE."
        ),
        (
            "That urinary obstruction is handled. Stenting or diversion is supportive and does not "
            "address kill margin; obstruction can kill a dog with controlled tumour."
        ),
        (
            "That piroxicam-based protocols are curative. They give useful responses but not "
            "durable clearance in most trigonal invasive cases."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
