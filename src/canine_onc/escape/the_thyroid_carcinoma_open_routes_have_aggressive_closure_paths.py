"""Thyroid carcinoma's ten open routes graded by their aggressive-program paths.

Canine thyroid carcinoma is the most common canine endocrine neoplasm (follicular,
medullary, or C-cell origin). Invasive thyroid carcinoma frequently involves the caudal
larynx, cervical vessels, and regional lymph nodes; distant pulmonary metastasis is
common. The registry decider leaves all ten routes open; the aggressive program
combines thyroidectomy with en-bloc regional dissection + I-131 radioactive iodine for
iodine-avid follicular carcinoma + hypofractionated RT for unresectable disease +
toceranib for the heterogeneous and metastatic tail.

**The grading, route by route.**
  * L1 efflux, L2 target, L3 bypass, L4 apoptosis, L5 persister, L7 heterogeneity,
    L8 microenvironment, L10 metabolic — surgery + hypofractionated RT covers these
    locoregionally (Barber 2007, J Am Anim Hosp Assoc; Turrel et al. 1985, J Am Vet
    Med Assoc; Worth et al. 2005, Aust Vet J). CLOSABLE_NOW.
  * L9 immune — toceranib has documented activity in canine thyroid carcinoma with
    objective responses (London et al. 2012, Clin Cancer Res). CLOSABLE_NOW.
  * L6 metastatic reservoir — pulmonary metastasis is the dominant failure mode in
    advanced canine thyroid carcinoma. I-131 is a systemic-reach arm for iodine-
    avid follicular carcinomas (~40% of canine cases concentrate iodine measurably);
    it is REAL_PATH with a canine iodine-avidity assessment milestone. Non-iodine-
    avid thyroid carcinoma distant metastatic clearance has no precedent and that
    subset remains SPECULATIVE. At taxonomy tier the dominant case grades
    SPECULATIVE because iodine avidity is the exception not the rule.

**The honest ceiling.** Resectable iodine-avid follicular thyroid carcinoma has
durable control with surgery + I-131. Non-iodine-avid medullary or anaplastic thyroid
carcinoma with distant metastasis is at the L6 wall. Compressive upper airway
obstruction is an independent competing risk.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_thyroid_carcinoma_translational_ledger",
    "the_thyroid_carcinoma_paths_claim",
    "thyroid_carcinoma_forward_paths",
    "what_the_thyroid_carcinoma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    barber = "Barber 2007, J Am Anim Hosp Assoc"
    turrel = "Turrel et al. 1985, J Am Vet Med Assoc"
    worth = "Worth et al. 2005, Aust Vet J"
    london = "London et al. 2012, Clin Cancer Res"
    surg_rt = f"{barber}; {worth}"
    i131 = f"{turrel}; {worth}"
    arms = []
    for tag, milestone in [
        ("L1", "surg-rt-efflux-independent"),
        ("L2", "surg-rt-target-independent"),
        ("L3", "surg-rt-bypass-independent"),
        ("L4", "surg-rt-apoptosis-independent"),
        ("L5", "surg-rt-persister"),
        ("L7", "surg-rt-heterogeneity"),
        ("L8", "surg-rt-microenv"),
        ("L10", "surg-rt-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="thyroidectomy + hypofractionated RT (bar-meeting locoregional)",
            exists_today=True,
            precedent=surg_rt,
            requirement="surgery + RT covers locoregional thyroid tumour independent of driver",
            falsifier="locoregional relapse despite R0 thyroidectomy and RT",
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="toceranib (objective responses measured in canine thyroid carcinoma)",
        exists_today=True,
        precedent=london,
        requirement="toceranib gives bar-meeting kill with immune-modulatory component",
        falsifier="no measurable response to toceranib in canine thyroid carcinoma",
        milestone_name="toceranib-thyroid-activity",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="I-131 systemic iodine for iodine-avid pulmonary metastasis (buildable protocol)",
        exists_today=False,
        precedent=i131,
        requirement="I-131 at therapeutic dose durably clears iodine-avid pulmonary metastasis",
        falsifier="non-iodine-avid pulmonary metastasis or failure despite I-131 protocol",
        milestone_name="i131-pulmonary-iodine-avid-reach",
    ))
    # Routes added by reports 473-475, each graded honestly: an empty precedent means
    # no real-world arm is named for that route, which grades the path SPECULATIVE and
    # correctly denies this disease a durable-if-delivered verdict.
    arms.append(RouteArm(
        route_tag="L11",
        named_agent=(
            "endoluminal tracheal stenting to hold the airway while cytoreduction and "
            "radiotherapy act on the compressing mass"
        ),
        exists_today=False,
        precedent=(
            "Endoluminal self-expanding tracheal stents in dogs with tracheal collapse gave a "
            "median survival of 502 days with 78% alive at 6 months and 60% at 1 year, against a "
            "37% incidence of serious complications including granuloma formation, pneumonia, "
            "material failure and stent migration (PMID:28291400). The device and the technique "
            "exist in dogs; the indication does not, because collapse is intraluminal cartilage "
            "failure and thyroid compression is an extrinsic mass."
        ),
        requirement=(
            "keeping the airway patent for the weeks a definitive radiotherapy course needs, in a "
            "dog whose obstruction is extrinsic rather than intraluminal"
        ),
        falsifier=(
            "a stent sized for intraluminal collapse cannot resist extrinsic compression from a "
            "cervical mass, or the compressed segment lies above the stentable trachea, in which "
            "case the airway cannot be held by this route at all"
        ),

        milestone_name="airway-held-open-through-treatment",
    ))
    arms.append(RouteArm(
        route_tag="L12",
        named_agent=(
            "rivaroxaban, with or without clopidogrel, against the thrombotic deaths that "
            "outnumber the cancer deaths in this population"
        ),
        exists_today=True,
        precedent=(
            "Rivaroxaban at a median 1.2 mg/kg/day in 34 dogs, 85.3% of them on concurrent "
            "clopidogrel, gave 76.5% survival to discharge with confirmed or suspected "
            "thromboembolism in 20.6%; gastrointestinal bleeding occurred in 14.7%, exclusively "
            "in dogs also receiving corticosteroids and mycophenolate, including one fatal event "
            "(PMID:42750239). The veterinary consensus on monitoring these drugs records how thin "
            "the evidence base still is (PMID:30654420)."
        ),
        requirement=(
            "reducing the deaths from causes unrelated to the thyroid tumour, which in the source "
            "cohort were 19 of 39 and carried a thrombosis hazard ratio of 2.73"
        ),
        falsifier=(
            "antithrombotic prophylaxis shifts the cause of death rather than the rate, trading "
            "thrombosis for the gastrointestinal haemorrhage that the published cohort saw in "
            "14.7% of dogs on concurrent immunosuppression"
        ),

        milestone_name="competing-mortality-reduced",
    ))
    return tuple(arms)


def build_thyroid_carcinoma_translational_ledger():
    return build_aggressive_forward(
        disease="thyroid_carcinoma",
        arms=_arms(),
        report_tag="report-283",
        source_module=(
            "canine_onc.escape.the_thyroid_carcinoma_open_routes_have_aggressive_closure_paths"
        ),
    )


def thyroid_carcinoma_forward_paths() -> dict[str, object]:
    report = build_thyroid_carcinoma_translational_ledger().forward_report()
    report["airway_obstruction_is_an_independent_competing_risk"] = True
    return report


def the_thyroid_carcinoma_paths_claim() -> Claim:
    r = thyroid_carcinoma_forward_paths()
    return Claim(
        name="the_thyroid_carcinoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (thyroidectomy + hypofractionated RT + I-131 for iodine-"
            f"avid + toceranib), {len(r['closable_now'])} of thyroid carcinoma's open routes are "
            f"CLOSABLE_NOW and {len(r['real_path'])} is REAL_PATH (L6 I-131 pulmonary protocol for "
            f"iodine-avid subset); non-iodine-avid distant metastatic clearance remains open. "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"Airway obstruction is an independent competing risk. The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_thyroid_carcinoma_open_routes_have_aggressive_closure_paths::"
                "thyroid_carcinoma_forward_paths"
            ),
            note=(
                "derived from the registry thyroid carcinoma decider plus ten named arms with cited "
                "real canine precedents; L6 is REAL_PATH for iodine-avid follicular carcinoma under "
                "a buildable full I-131 pulmonary protocol; taxonomy-tier bar/kill is modelled"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "thyroid_carcinoma"),
    )


def what_the_thyroid_carcinoma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That non-iodine-avid thyroid carcinoma is closable. Medullary and anaplastic thyroid "
            "carcinoma metastasis has no durable-clearance precedent; the L6 REAL_PATH applies to "
            "iodine-avid follicular carcinoma only."
        ),
        (
            "That I-131 at therapeutic dose is routine for canine pulmonary metastasis. Dosing and "
            "containment logistics limit canine availability; buildable rather than routine."
        ),
        (
            "That airway obstruction is handled. Upper airway compression from large cervical "
            "masses can kill a dog with controlled tumour; it is an independent competing risk."
        ),
        (
            "That the airway or the competing mortality is closed. The tracheal-stent precedent "
            "is canine tracheal COLLAPSE, an intraluminal cartilage failure, not extrinsic "
            "compression by a cervical mass, and it carried a 37% serious-complication rate "
            "(PMID:28291400). The antithrombotic precedent is 34 dogs with immune-mediated "
            "haemolytic anaemia, not thyroid carcinoma (PMID:42750239); the indication is a "
            "transfer."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
