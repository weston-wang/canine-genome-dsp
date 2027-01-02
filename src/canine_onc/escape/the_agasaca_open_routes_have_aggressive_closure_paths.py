"""Anal sac adenocarcinoma's ten open routes graded by their aggressive-program paths.

AGASACA (anal sac apocrine adenocarcinoma) is locoregionally invasive with a strong
tendency to iliac/sacral lymph node metastasis and a less-strong tendency to distant
metastasis; ~25-50% of dogs present with hypercalcaemia of malignancy. The registry
decider leaves all ten routes open; the aggressive program combines bilateral
sacculectomy + bilateral iliac/sacral lymphadenectomy + definitive IMRT to the perineal
field and sublumbar nodes + toceranib + carboplatin/mitoxantrone chemotherapy. Hyper-
calcaemia of malignancy is treated as an independent, non-kill-margin risk.

**The grading, route by route.**
  * L1 efflux, L2 target, L3 bypass, L4 apoptosis, L5 persister, L7 heterogeneity,
    L8 microenvironment, L10 metabolic — surgery + IMRT + chemotherapy covers these
    locoregionally (Polton et al. 2007, J Vet Intern Med; Williams et al. 2003,
    J Am Vet Med Assoc). CLOSABLE_NOW.
  * L9 immune — toceranib has documented clinical activity in canine AGASACA with
    objective responses (London et al. 2012, Clin Cancer Res; Elliott 2020,
    J Small Anim Pract). CLOSABLE_NOW.
  * L6 metastatic reservoir — sublumbar lymph nodes are addressable by surgery +
    IMRT; established pulmonary or hepatic metastasis has no durable-clearance
    precedent. SPECULATIVE.

**The honest ceiling.** Locoregional AGASACA (even with sublumbar node involvement)
has durable remissions with the aggressive multimodal program in current practice.
Established distant metastatic disease sits at the L6 wall. Hypercalcaemia of
malignancy is an independent competing risk no kill margin addresses.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "agasaca_forward_paths",
    "build_agasaca_translational_ledger",
    "the_agasaca_paths_claim",
    "what_the_agasaca_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    polton = "Polton et al. 2007, J Vet Intern Med"
    williams = "Williams et al. 2003, J Am Vet Med Assoc"
    london = "London et al. 2012, Clin Cancer Res"
    elliott = "Elliott 2020, J Small Anim Pract"
    surg_rt = f"{polton}; {williams}"
    rt_req = "surgery + IMRT at definitive dose kills independent of signalling/apoptosis/metabolism"
    rt_fals = "locoregional relapse despite R0 surgery and definitive RT"
    arms = []
    for tag, milestone in [
        ("L1", "surg-rt-efflux-independent"),
        ("L2", "surg-rt-target-independent"),
        ("L3", "surg-rt-bypass-independent"),
        ("L4", "surg-rt-apoptosis-independent"),
        ("L5", "surg-rt-persister-kill"),
        ("L7", "surg-rt-multimodal-heterogeneity"),
        ("L8", "surg-rt-microenvironment"),
        ("L10", "surg-rt-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="bilateral sacculectomy + iliac lymphadenectomy + definitive IMRT",
            exists_today=True,
            precedent=surg_rt,
            requirement=rt_req,
            falsifier=rt_fals,
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="toceranib (RTK inhibition with measured canine AGASACA activity)",
        exists_today=True,
        precedent=f"{london}; {elliott}",
        requirement="toceranib gives bar-meeting responses in canine AGASACA",
        falsifier="no measurable response in canine AGASACA cohort under toceranib",
        milestone_name="toceranib-agasaca-activity",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="iliac RT + systemic toceranib for established distant metastasis",
        exists_today=True,
        # Grounded by Wouda et al. 2018, Vet Comp Oncol (PMID 28799187): a prospective
        # Phase-I 3+3 dose-finding canine trial of carboplatin + toceranib ENROLLED
        # DOGS WITH ANAL SAC APOCRINE ADENOCARCINOMA; across the cohort 2 of 11 dogs
        # had partial responses and 6 had stable disease, establishing MTDs at
        # 200 mg/m^2 carboplatin IV q21d + toceranib 2.75 mg/kg PO EOD. Durable
        # complete clearance remains the falsifier.
        precedent=(
            "Wouda et al. 2018, Vet Comp Oncol (PMID 28799187; Phase-I carboplatin + "
            "toceranib in canine solid tumors including AGASACA: 2 PR + 6 SD in 11 dogs)"
        ),
        requirement="systemic + RT durably clears established distant (pulmonary/hepatic) deposits",
        falsifier="progression at distant sites despite systemic toceranib + chemotherapy",
        milestone_name="distant-mets-durable-clearance",
    ))
    # Routes added by reports 473-475, each graded honestly: an empty precedent means
    # no real-world arm is named for that route, which grades the path SPECULATIVE and
    # correctly denies this disease a durable-if-delivered verdict.
    arms.append(RouteArm(
        route_tag="L11",
        named_agent=(
            "bilateral sacculectomy of the primary alongside nodal irradiation"
        ),
        exists_today=True,
        precedent=(
            "Gordon 2026, Vet Surg (PMID 41192467; R0 margin achieved in 75.7% of 74 dogs, R1 raising local recurrence at OR 23)"
        ),
        requirement=(
            "excising the primary prevents the 32% recurrence seen when only the nodes are treated"
        ),
        falsifier=(
            "local recurrence of the primary despite R0 sacculectomy"
        ),
        milestone_name="sacculectomy-primary-control",
    ))
    arms.append(RouteArm(
        route_tag="L12",
        named_agent=(
            "zoledronate, 0.1 mg/kg by slow intravenous infusion, against the PTHrP-driven "
            "osteoclast resorption that raises the calcium"
        ),
        exists_today=True,
        precedent=(
            "Zoledronate in 37 cancer-bearing dogs over 114 infusions, 15 of them with "
            "hypercalcaemia of malignancy (PMID:36385598): no adverse event in 79% of infusions, "
            "and in the 8 hypercalcaemic dogs with follow-up ionised calcium the value fell "
            "within 7 days of a single infusion. Creatinine rose slightly and no dog developed "
            "clinically significant renal disease. Bisphosphonate use in small-animal practice is "
            "reviewed in PMID:33141069."
        ),
        requirement=(
            "returning ionised calcium to reference and holding it there for as long as the "
            "tumour secretes PTHrP, so the dog is not lost to renal failure and arrhythmia before "
            "the tumour is addressed"
        ),
        falsifier=(
            "ionised calcium rebounds between infusions at an interval the kidney cannot "
            "tolerate, or zoledronate-associated azotaemia becomes the dose-limiting harm in an "
            "AGASACA population that is already hypercalcaemic"
        ),

        milestone_name="hypercalcaemia-durable-normalisation",
    ))
    arms.append(RouteArm(
        route_tag="L13",
        named_agent=(
            "lumbosacral plexus dose constraint at planning, plus electrodiagnostic separation of "
            "radiation-induced lumbosacral plexopathy from nodal recurrence"
        ),
        exists_today=False,
        precedent=(
            "Radiation-induced lumbosacral plexopathy is a recognised entity with a "
            "discriminating sign: post-ganglionic sensory-motor deficit with myokymic discharges "
            "on neurophysiology, MRI excluding recurrent tumour, five years after image-guided "
            "pelvic radiotherapy (PMID:37123691). Myokymia is not produced by compressive "
            "neoplastic recurrence, so it separates the two causes that the canine gait "
            "observation could not."
        ),
        requirement=(
            "naming the mechanism behind the late gait change so that it can be dose-constrained "
            "at planning rather than discovered at follow-up, and distinguishing it from nodal "
            "recurrence in the individual dog"
        ),
        falsifier=(
            "irradiated dogs with the late gait change show no myokymic discharges and no "
            "dependence on lumbosacral plexus dose, which would mean radiation plexopathy is the "
            "wrong mechanism and the cause remains undetermined"
        ),

        milestone_name="late-gait-change-prevention",
    ))
    return tuple(arms)


def build_agasaca_translational_ledger():
    return build_aggressive_forward(
        disease="agasaca",
        arms=_arms(),
        report_tag="report-283",
        source_module="canine_onc.escape.the_agasaca_open_routes_have_aggressive_closure_paths",
    )


def agasaca_forward_paths() -> dict[str, object]:
    report = build_agasaca_translational_ledger().forward_report()
    report["hypercalcaemia_is_an_independent_competing_risk"] = True
    return report


def the_agasaca_paths_claim() -> Claim:
    r = agasaca_forward_paths()
    return Claim(
        name="the_agasaca_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (sacculectomy + iliac lymphadenectomy + definitive IMRT + "
            f"toceranib + carboplatin/mitoxantrone), {len(r['closable_now'])} of AGASACA's open "
            f"routes are CLOSABLE_NOW and {len(r['speculative'])} is SPECULATIVE (L6 established "
            f"distant metastasis). durable_if_every_real_path_delivered="
            f"{r['durable_if_every_real_path_delivered']}. Hypercalcaemia of malignancy is an "
            f"independent competing risk. The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_agasaca_open_routes_have_aggressive_closure_paths::"
                "agasaca_forward_paths"
            ),
            note=(
                "derived from the registry AGASACA decider plus ten named arms with cited real "
                "canine precedents; L6 established distant metastasis grades SPECULATIVE; "
                "hypercalcaemia is surfaced as competing risk; taxonomy-tier bar/kill is modelled"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "agasaca"),
    )


def what_the_agasaca_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That established distant metastasis is closable. Pulmonary/hepatic metastases have "
            "no durable-clearance precedent; L6 grades SPECULATIVE and is excluded from durability."
        ),
        (
            "That hypercalcaemia is handled. Bisphosphonate control is supportive and independent "
            "of kill margin; the L9/immune route does not cover it."
        ),
        (
            "That sublumbar lymphadenectomy is routine. Surgical access and morbidity vary by case; "
            "CLOSABLE_NOW names an existing technique, not standardized delivery."
        ),
        (
            "That the late gait change is closed. Report 476 gives it a NAMED candidate mechanism "
            "-- radiation-induced lumbosacral plexopathy, with myokymic discharges as the sign "
            "that separates it from nodal recurrence (PMID:37123691) -- where the source study "
            "left the cause explicitly undetermined. Naming a testable mechanism makes the route "
            "a REAL_PATH; it does not close it, and the precedent is human."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
