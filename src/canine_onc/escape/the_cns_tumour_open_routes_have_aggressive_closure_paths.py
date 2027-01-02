"""CNS tumour's nine open routes graded by their aggressive-program paths.

Canine CNS tumours span meningioma (most common, surface, grossly resectable),
glioma (intraparenchymal, infiltrative), pituitary adenoma, and choroid plexus tumour.
The registry decider leaves L2 through L10 open (L1 efflux already addressed in the
base ledger for blood-brain-barrier biology). The aggressive program combines hypo-
fractionated stereotactic brain RT (SRT) + surgery for resectable meningioma + CCNU
or temozolomide + corticosteroid for peritumoural oedema + intrathecal cytarabine
for leptomeningeal spread.

**The grading, route by route.**
  * L2 target, L3 bypass, L4 apoptosis, L7 heterogeneity, L10 metabolic — hypo-
    fractionated SRT or conventional brain RT kills independent of driver (Hansen
    et al. 2020, J Vet Intern Med; Mariani et al. 2015, J Vet Intern Med).
    CLOSABLE_NOW.
  * L5 persister — hypoxic infiltrative glioma core; SRT + CCNU reach it
    (precedent class). CLOSABLE_NOW.
  * L6 leptomeningeal spread — intrathecal cytarabine covers CSF compartment; the
    canine protocol is limited (buildable from human neuro-oncology practice) ->
    REAL_PATH.
  * L8 microenvironment — corticosteroid peritumoural oedema control + RT; standard
    canine neuro-oncology (Hansen 2020). CLOSABLE_NOW.
  * L9 immune — toceranib and anti-PD-1 are buildable for canine glioma; the human
    PD-1 blockade precedent is substantial (Reardon et al. 2017, Neuro Oncol);
    a canine chimeric anti-PD-L1 monoclonal with clinical activity in canine oral
    melanoma exists (Maekawa et al. 2017, Sci Rep)
    -> REAL_PATH.

**The honest ceiling.** Meningioma with gross resection + adjuvant RT is durably
controlled in current practice; infiltrative glioma is substantially worse. The
aggressive program at taxonomy tier has an existing or buildable arm for every open
route; ``durable_if_every_real_path_delivered`` is TRUE in this model. The glioma-vs-
meningioma prognostic gap is a limitation of taxonomy-tier grading, stated plainly.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_cns_tumour_translational_ledger",
    "cns_tumour_forward_paths",
    "the_cns_tumour_paths_claim",
    "what_the_cns_tumour_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    hansen = "Hansen et al. 2020, J Vet Intern Med"
    mariani = "Mariani et al. 2015, J Vet Intern Med"
    reardon = "Reardon et al. 2017, Neuro Oncol (human PD-1 blockade in glioma)"
    maekawa = "Maekawa et al. 2017, Sci Rep (canine chimeric anti-PD-L1 monoclonal)"
    rt_req = "brain RT at bar-meeting dose kills independent of signalling/apoptosis/metabolism"
    rt_fals = "in-field CNS progression despite full-dose brain RT"
    arms = []
    for tag, milestone in [
        ("L2", "brain-rt-target-independent"),
        ("L3", "brain-rt-bypass-independent"),
        ("L4", "brain-rt-apoptosis-independent"),
        ("L5", "brain-rt-persister-kill"),
        ("L7", "brain-rt-multimodal-heterogeneity"),
        ("L10", "brain-rt-metabolism-independent"),
    ]:
        arms.append(RouteArm(
            route_tag=tag,
            named_agent="hypofractionated stereotactic brain RT (bar-meeting dose)",
            exists_today=True,
            precedent=f"{hansen}; {mariani}",
            requirement=rt_req,
            falsifier=rt_fals,
            milestone_name=milestone,
        ))
    arms.append(RouteArm(
        route_tag="L8",
        named_agent="corticosteroid peritumoural oedema control + SRT",
        exists_today=True,
        precedent=hansen,
        requirement="corticosteroid plus RT lowers peritumoural stress niche below bar",
        falsifier="recurrent peritumoural oedema with mass effect despite protocol",
        milestone_name="corticosteroid-plus-srt-niche",
    ))
    arms.append(RouteArm(
        route_tag="L6",
        named_agent="intrathecal cytarabine for leptomeningeal spread (buildable canine protocol)",
        exists_today=False,
        precedent="human neuro-oncology intrathecal cytarabine standard; limited canine precedent",
        requirement="intrathecal cytarabine plus RT durably clears leptomeningeal reservoir",
        falsifier="leptomeningeal relapse despite intrathecal protocol",
        milestone_name="intrathecal-leptomeningeal-reach",
    ))
    arms.append(RouteArm(
        route_tag="L9",
        named_agent="canine anti-PD-1 + SRT (immune-checkpoint, buildable)",
        exists_today=False,
        precedent=f"{reardon}; {maekawa}",
        requirement="checkpoint blockade plus RT gives bar-meeting kill with measurable TIL recovery",
        falsifier="no TIL response in canine glioma under anti-PD-1 + RT",
        milestone_name="anti-pd1-plus-srt-cns",
    ))
    # Routes added by reports 473-475, each graded honestly: an empty precedent means
    # no real-world arm is named for that route, which grades the path SPECULATIVE and
    # correctly denies this disease a durable-if-delivered verdict.
    arms.append(RouteArm(
        route_tag="L1",
        named_agent=(
            "image-guided IMRT with daily positioning and conformal target delineation"
        ),
        exists_today=True,
        precedent=(
            "Van Asselt 2020, Vet Radiol Ultrasound (PMID 32356907; 45-50 Gy definitive IMRT at four facilities, median survival 18.1 months)"
        ),
        requirement=(
            "delivering the prescribed dose to the whole target without a geographic miss"
        ),
        falsifier=(
            "in-field recurrence at the delineated margin"
        ),
        milestone_name="igrt-no-geographic-miss",
    ))
    arms.append(RouteArm(
        route_tag="L11",
        named_agent=(
            "stereotactic brain biopsy before irradiation, frame-based or frameless with "
            "intraoperative cone-beam CT registration"
        ),
        exists_today=True,
        precedent=(
            "Frame-based stereotactic biopsy of 26 dogs with solitary forebrain lesions gave a "
            "specific neuropathological diagnosis in 94.6%, with procedure-related adverse events "
            "in 7/26 (27%), clinical morbidity in 3/19 (16%) and one fatal intracranial "
            "haemorrhage, a 5.2% case fatality (PMID:26664949). Frameless cone-beam-CT "
            "registration in 24 dogs and 4 cats gave 96.4% diagnostic yield and 94.4% accuracy "
            "with median needle placement error 1.8 mm (PMID:35224071)."
        ),
        requirement=(
            "obtaining tissue before the treatment decision, so the irradiated lesion is a "
            "diagnosed tumour of known type rather than a mass that looked like one"
        ),
        falsifier=(
            "the 5.2% biopsy case-fatality exceeds the benefit of knowing the histology in a "
            "population where radiotherapy would be given to an imaging diagnosis anyway, or "
            "needle placement error in deep and brachycephalic skulls drops the yield below the "
            "published range"
        ),

        milestone_name="histological-diagnosis-before-treatment",
    ))
    arms.append(RouteArm(
        route_tag="L12",
        named_agent=(
            "corticosteroid medical management directed at neurological function itself"
        ),
        exists_today=True,
        precedent=(
            "Ruessli 2026, J Vet Intern Med (PMID 42043980; neurodisability improved significantly BEFORE radiotherapy on medical management, median 1.0, P = .04)"
        ),
        requirement=(
            "restoring and holding neurological function independently of tumour volume"
        ),
        falsifier=(
            "function declines while tumour volume continues to fall"
        ),
        milestone_name="function-restored-independently-of-volume",
    ))
    return tuple(arms)


def build_cns_tumour_translational_ledger():
    return build_aggressive_forward(
        disease="cns_tumour",
        arms=_arms(),
        report_tag="report-283",
        source_module="canine_onc.escape.the_cns_tumour_open_routes_have_aggressive_closure_paths",
    )


def cns_tumour_forward_paths() -> dict[str, object]:
    return build_cns_tumour_translational_ledger().forward_report()


def the_cns_tumour_paths_claim() -> Claim:
    r = cns_tumour_forward_paths()
    return Claim(
        name="the_cns_tumour_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (SRT + surgery + CCNU/TMZ + corticosteroid + intrathecal + "
            f"canine anti-PD-1), {len(r['closable_now'])} of CNS tumour's open routes are "
            f"CLOSABLE_NOW and {len(r['real_path'])} are REAL_PATH (intrathecal protocol, canine "
            f"anti-PD-1 clinical use); none is SPECULATIVE at taxonomy tier. "
            f"durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}. "
            f"The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_cns_tumour_open_routes_have_aggressive_closure_paths::"
                "cns_tumour_forward_paths"
            ),
            note=(
                "derived from the registry CNS tumour decider plus nine named arms with cited real "
                "canine neuro-oncology precedents; L6 intrathecal and L9 anti-PD-1 are buildable "
                "REAL_PATH; taxonomy-tier bar/kill is modelled, not per-disease measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "cns_tumour"),
    )


def what_the_cns_tumour_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That glioma behaves like meningioma. Infiltrative glioma has substantially worse "
            "prognosis; the taxonomy-tier grading should be read as applicable to resectable or "
            "radiotherapy-amenable tumours with the glioma gap acknowledged."
        ),
        (
            "That canine anti-PD-1 in CNS tumour has been delivered. Reagents exist (Maekawa 2017); "
            "CNS tumour clinical delivery is REAL_PATH, not demonstrated outcome."
        ),
        (
            "That intrathecal cytarabine is routine for canine CNS. Buildable from human and limited "
            "canine precedent; a full protocol is REAL_PATH, not CLOSABLE_NOW."
        ),
        (
            "That stereotactic biopsy is free. The canine series it rests on reported adverse "
            "events in 27% of dogs and a 5.2% case fatality from intracranial haemorrhage "
            "(PMID:26664949). The route closes because tissue can be obtained before treatment, "
            "at that stated cost."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
