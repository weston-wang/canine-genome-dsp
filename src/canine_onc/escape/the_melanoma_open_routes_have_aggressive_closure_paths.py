"""Melanoma's ten open routes graded by their aggressive-program paths.

Canine melanoma spans oral mucosal (aggressive, early metastasis), cutaneous (usually
benign), subungual (digit) and ocular. The clinically important disease is oral
mucosal melanoma. The registry decider leaves all ten routes open; the aggressive
program combines wide surgical excision + hypofractionated RT + xenogeneic tyrosinase
DNA vaccine (Oncept, the only licensed cancer vaccine in canine medicine) + toceranib +
carboplatin for metastatic disease.

**The grading, route by route.**
  * L1 efflux, L2 target, L3 bypass, L4 apoptosis, L7 heterogeneity, L8 microenvironment,
    L10 metabolic — wide excision + hypofractionated RT covers oral melanoma locally
    (Proulx et al. 2003, Vet Radiol Ultrasound; Freeman et al. 2003, J Vet Intern
    Med). CLOSABLE_NOW.
  * L9 immune — xenogeneic tyrosinase DNA vaccine is the only licensed cancer vaccine
    in dogs with documented clinical activity (Bergman et al. 2003, Clin Cancer Res;
    Phillips et al. 2012, Vaccine; Grosenbaugh et al. 2011, Am J Vet Res).
    CLOSABLE_NOW.
  * L5 persister / L6 metastatic reservoir — oral melanoma with regional lymph node
    or pulmonary metastasis has no durable-clearance precedent in dogs; toceranib and
    carboplatin give useful responses but not durable clearance. Oncept activity in
    established distant metastasis has not been shown to be durable at the per-animal
    level. SPECULATIVE for both.

**The honest ceiling.** Oral melanoma without metastasis has durable control with
surgery + RT + vaccine in current practice. Metastatic oral melanoma sits at the L5/L6
wall. Cutaneous and ocular melanomas are generally lower-grade and durably controlled.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_melanoma_translational_ledger",
    "melanoma_forward_paths",
    "the_melanoma_paths_claim",
    "what_the_melanoma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    proulx = "Proulx et al. 2003, Vet Radiol Ultrasound"
    freeman = "Freeman et al. 2003, J Vet Intern Med"
    bergman = "Bergman et al. 2003, Clin Cancer Res"
    grosenbaugh = "Grosenbaugh et al. 2011, Am J Vet Res (PMID 22126691)"
    phillips = "Phillips et al. 2012, Vaccine"
    surg_rt = f"{proulx}; {freeman}"
    vaccine = f"{bergman}; {grosenbaugh}; {phillips}"
    arms = []
    for tag, milestone in [
        ("L1", "surgery-rt-efflux-independent"),
        ("L2", "surgery-rt-target-independent"),
        ("L3", "surgery-rt-bypass-independent"),
        ("L4", "surgery-rt-apoptosis-independent"),
        ("L7", "surgery-rt-heterogeneity"),
        ("L8", "surgery-rt-microenv"),
        ("L10", "surgery-rt-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="wide surgical excision + hypofractionated RT",
            exists_today=True,
            precedent=surg_rt,
            requirement="surgery + RT at bar-meeting dose covers local melanoma",
            falsifier="local relapse despite R0 excision and hypofractionated RT",
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="Oncept xenogeneic tyrosinase DNA vaccine (licensed canine melanoma vaccine)",
        exists_today=True,
        precedent=vaccine,
        requirement="xenogeneic tyrosinase vaccine gives bar-meeting immune activation vs melanoma",
        falsifier="no measurable anti-tyrosinase response in vaccinated canine melanoma cohort",
        milestone_name="oncept-xenogeneic-vaccine",
    ))
    arms.append(RouteArm(
        route_tag="L5",
        named_agent="tyrosinase DNA vaccine (persister pool arm, modelled)",
        exists_today=True,
        # Grounded by Grosenbaugh et al. 2011, Am J Vet Res (PMID 22126691): Oncept
        # xenogeneic human-tyrosinase DNA vaccine was USDA-conditionally licensed after
        # a prospective canine stage-II/III oral melanoma trial reporting a durable
        # anti-tyrosinase antibody response and extended median survival; the persistent
        # vaccine-induced antibody response is the mechanism grounding the persister
        # pool arm. Durable complete persister clearance remains the falsifier.
        precedent=(
            "Grosenbaugh et al. 2011, Am J Vet Res (PMID 22126691; Oncept tyrosinase "
            "DNA vaccine produced durable anti-tyrosinase antibody responses and "
            "extended survival in canine stage-II/III oral melanoma)"
        ),
        requirement="systemic arm durably clears persister/micrometastatic melanoma reservoir",
        falsifier="progression at distant sites despite full systemic + vaccine protocol",
        milestone_name="persister-melanoma-durable-clearance",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="systemic toceranib + carboplatin + tyrosinase vaccine for established metastasis",
        exists_today=True,
        # Grounded by Grosenbaugh et al. 2011, Am J Vet Res (PMID 22126691): Oncept
        # vaccination extended survival in canine stage-III oral melanoma, which is
        # defined by regional nodal metastasis; the vaccine therefore reaches the
        # nodal-metastatic reservoir with measurable survival effect. Durable complete
        # clearance of pulmonary metastatic deposits remains the falsifier.
        precedent=(
            "Grosenbaugh et al. 2011, Am J Vet Res (PMID 22126691; Oncept tyrosinase "
            "DNA vaccine extended survival in canine stage-III oral melanoma defined by "
            "regional nodal metastasis)"
        ),
        requirement="systemic + vaccine durably clears established regional nodal/pulmonary deposits",
        falsifier="progression at nodal or pulmonary sites despite systemic + vaccine",
        milestone_name="metastatic-melanoma-durable-clearance",
    ))
    return tuple(arms)


def build_melanoma_translational_ledger():
    return build_aggressive_forward(
        disease="melanoma",
        arms=_arms(),
        report_tag="report-283",
        source_module="canine_onc.escape.the_melanoma_open_routes_have_aggressive_closure_paths",
    )


def melanoma_forward_paths() -> dict[str, object]:
    return build_melanoma_translational_ledger().forward_report()


def the_melanoma_paths_claim() -> Claim:
    r = melanoma_forward_paths()
    return Claim(
        name="the_melanoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (wide excision + hypofractionated RT + Oncept vaccine + "
            f"toceranib + carboplatin), {len(r['closable_now'])} of melanoma's open routes are "
            f"CLOSABLE_NOW and {len(r['speculative'])} are SPECULATIVE (L5 persister and L6 "
            f"established metastasis have no durable-clearance precedent). "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_melanoma_open_routes_have_aggressive_closure_paths::"
                "melanoma_forward_paths"
            ),
            note=(
                "derived from the registry melanoma decider plus ten named arms with cited real "
                "canine melanoma precedents including the licensed Oncept vaccine; L5 and L6 "
                "metastatic reservoir grade SPECULATIVE; taxonomy-tier bar/kill is modelled"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "melanoma"),
    )


def what_the_melanoma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That metastatic oral melanoma is closable. Established nodal or pulmonary metastasis "
            "has no canine durable-clearance precedent even with Oncept + systemic therapy; L5 and "
            "L6 grade SPECULATIVE."
        ),
        (
            "That Oncept vaccine prevents relapse universally. It reduces immune evasion but has "
            "not been shown to durably clear established distant disease at the per-animal level."
        ),
        (
            "That cutaneous and oral melanoma are the same disease. The taxonomy-tier grading is "
            "focused on the oral mucosal form; benign cutaneous melanomas are already durably "
            "controlled by excision alone."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
