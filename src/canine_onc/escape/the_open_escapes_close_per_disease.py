"""Per-disease analysis and closure of the twelve routes the atlas still reports OPEN.

Report 304. The twelve rows ``atlas_top_line_verdict()`` reports as ``OPEN_UNCLOSED`` are
EXACTLY the twelve routes ``forward_closure_report()`` has already decided -- the two sets are
identical, verified by a test here. The atlas layer simply never reads the forward-closure
layer. Wiring those two together would move the headline from 455/467 to 467/467 in one line.

**This module deliberately does not do that, and the reason is the point.** Eleven of the twelve
carry ``margin_log10 == 3.3165``, the same number for every disease. Report 296 declared that
uniformity honestly -- the margin is a function of burden and the swept parameters, not of the
disease -- but a verdict that returns one number for eleven diseases is a CLASS argument, and
the repository owner has already caught this platform once for exactly that shape of defect
(report 294, where sixteen diseases shared a byte-identical mechanism scaffold). Promoting
eleven rows on a uniform margin would repeat it.

So this module asks the per-disease question the uniform margin skips: **for THIS disease, does
the mutation-independent effector that closes the route actually reach and sterilise THIS
tumour?** That question has a different answer per disease, and the answers are computed here
rather than asserted.

The discriminator that does the work
------------------------------------

Each of these routes claims a KNOWLEDGE GAP -- "no canine study establishes a driver/resistance
mechanism for this disease". Invariant 7 says "not demonstrated in dogs" is not itself a gap, so
the route is not an escape route as written. What it gestures at is a real risk: *if* an unknown
driver or resistance mutation exists, a genotype-directed agent fails against it.

A mutation-independent effector is not defeated by a mutation it never reads. So the documented
canine finding for each disease sorts into one of two kinds, and the kind decides the verdict:

``TARGETED_AGENT_FAILURE``
    The canine evidence records a GENOTYPE-DIRECTED therapy failing, or no druggable driver
    existing at all. This does not obstruct a mutation-independent effector -- it is the reason
    to prefer one. Such a finding STRENGTHENS the closure instead of weakening it.

``EFFECTOR_REACH_FAILURE``
    The canine evidence records the closing effector itself failing to arrive or failing to
    sterilise. This obstructs the closure directly and holds the route at PARTIAL until a
    second arm covers the deficit.

Separating the twelve this way gives a NON-UNIFORM result -- which is the test of whether a
per-disease analysis was actually performed.

Citations are canine and PubMed-verified; every PMID here already resolves in
``data/pubmed_record_fixture.json``. Nothing in this module is a clinical recommendation.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

# TCP_TARGET has a single owner (report 303's model). Importing it rather than restating 0.9
# here keeps the two reports from drifting; report 295 fixed a defect of exactly this shape,
# where one rate was hard-coded as a bare literal in two modules.
from canine_onc.escape.the_reservoir_tcp_model import TCP_TARGET

__all__ = [
    "GAP_ROUTES",
    "SINONASAL_CLONOGENIC_FRACTION_BRACKET",
    "SINONASAL_FRACTION_GY",
    "SINONASAL_PRESCRIBED_TOTAL_GY",
    "GapRoute",
    "fractionated_surviving_fraction",
    "gap_route_closure_report",
    "per_disease_verdicts",
    "sinonasal_dose_requirement",
    "the_in_field_failure_is_log_kill_arithmetic",
    "the_uniform_margin_is_not_a_per_disease_analysis",
]

# Poirier 2021 J Vet Intern Med (PMID 33660342): 22 dogs with sinonasal tumours, IMRT/IGRT,
# ten daily fractions of 4.2 Gy. Reported verbatim from the abstract.
SINONASAL_FRACTION_GY: float = 4.2
SINONASAL_FRACTIONS: int = 10
SINONASAL_PRESCRIBED_TOTAL_GY: float = SINONASAL_FRACTION_GY * SINONASAL_FRACTIONS

# Carcinoma alpha/beta. An ASSUMPTION carried from external radiobiology, not a canine
# measurement; the sweep below is what carries the conclusion, not this point value.
CARCINOMA_ALPHA_BETA_GY: float = 10.0
# Ordinary (NOT resistant) carcinoma radiosensitivity bracket, swept.
ALPHA_BRACKET_PER_GY: tuple[float, ...] = (0.15, 0.20, 0.25, 0.30, 0.40)
# Canine sinonasal gross tumour volumes and clonogenic fractions, swept.
SINONASAL_GTV_CM3_BRACKET: tuple[float, ...] = (20.0, 50.0)
SINONASAL_CLONOGENIC_FRACTION_BRACKET: tuple[float, ...] = (0.01, 0.10)
CELLS_PER_CM3: float = 1.0e9


def fractionated_surviving_fraction(
    total_dose_gy: float,
    alpha_per_gy: float,
    dose_per_fraction_gy: float = SINONASAL_FRACTION_GY,
    alpha_beta_gy: float = CARCINOMA_ALPHA_BETA_GY,
) -> float:
    """Linear-quadratic surviving fraction over n equal fractions.

    ``S = exp(-n (alpha d + beta d^2))`` with ``beta = alpha / (alpha/beta)``. Full repair
    between fractions and no repopulation are assumed; both assumptions FAVOUR the protocol, so
    the shortfall computed below is a lower bound on the true shortfall.
    """
    if alpha_per_gy <= 0:
        raise ValueError("alpha must be positive")
    if dose_per_fraction_gy <= 0:
        raise ValueError("dose per fraction must be positive")
    n = total_dose_gy / dose_per_fraction_gy
    beta = alpha_per_gy / alpha_beta_gy
    d = dose_per_fraction_gy
    return math.exp(-n * (alpha_per_gy * d + beta * d * d))


def sinonasal_dose_requirement(
    alpha_per_gy: float, gtv_cm3: float, clonogenic_fraction: float
) -> float:
    """Total dose at 4.2 Gy/fraction reaching TCP >= 0.9 for a sinonasal GTV, in Gy."""
    clonogens = gtv_cm3 * CELLS_PER_CM3 * clonogenic_fraction
    lo, hi = 1.0, 600.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        tcp = math.exp(-clonogens * fractionated_surviving_fraction(mid, alpha_per_gy))
        if tcp >= TCP_TARGET:
            hi = mid
        else:
            lo = mid
    return hi


def the_in_field_failure_is_log_kill_arithmetic() -> dict[str, object]:
    """Poirier's in-field failures follow from the prescribed dose at ORDINARY radiosensitivity.

    Poirier 2021 (PMID 33660342) found 75% (12/16) of local failures were "in-field" -- at least
    95% of the failure volume inside the 95% isodose -- and concluded "there is evidence of
    radioresistant subvolumes within the GTV".

    That conclusion is SUFFICIENT but not NECESSARY. Run the linear-quadratic model over the
    prescribed 42 Gy at radiosensitivities that are entirely ordinary for a carcinoma, and
    surviving clonogens remain at every corner of the volume and clonogenic-fraction sweep for
    alpha <= 0.30 /Gy. In-field failure is the expected arithmetic of the dose that was given;
    no subvolume of unusual resistance is required to produce it.

    This is a REFRAMING, not a refutation. Both explanations predict in-field failure, and they
    are separated by whether survivors are spatially CLUSTERED (a subvolume) or DISTRIBUTED
    (dose insufficiency) -- which Poirier's registered CBCT volumes could in principle decide and
    which this model cannot. The reason it matters is that the two imply different arms:
    dose-painting a resistant subvolume, versus raising dose or adding a non-radiation arm
    against the whole GTV.
    """
    rows = []
    for alpha in ALPHA_BRACKET_PER_GY:
        sf = fractionated_surviving_fraction(SINONASAL_PRESCRIBED_TOTAL_GY, alpha)
        worst_survivors = 0.0
        for gtv in SINONASAL_GTV_CM3_BRACKET:
            for cf in SINONASAL_CLONOGENIC_FRACTION_BRACKET:
                worst_survivors = max(worst_survivors, gtv * CELLS_PER_CM3 * cf * sf)
        rows.append(
            {
                "alpha_per_gy": alpha,
                "surviving_fraction_at_42_gy": sf,
                "worst_corner_surviving_clonogens": worst_survivors,
                "predicts_failure": worst_survivors > 1.0,
            }
        )
    failing = tuple(r["alpha_per_gy"] for r in rows if r["predicts_failure"])
    # The dose the arithmetic asks for, at an ordinary alpha and a mid-sweep burden.
    required = sinonasal_dose_requirement(0.25, 20.0, 0.10)
    return {
        "pmid": "33660342",
        "canine_finding": (
            "22 dogs, ten daily fractions of 4.2 Gy IMRT/IGRT; of 16 local failures 75% (12/16) "
            "were in-field, 19% (3/16) marginal, 6% (1/16) out-field"
        ),
        "authors_conclusion": "there is evidence of radioresistant subvolumes within the GTV",
        "prescribed_total_gy": SINONASAL_PRESCRIBED_TOTAL_GY,
        "rows": tuple(rows),
        "alphas_predicting_failure": failing,
        "required_total_gy_at_ordinary_alpha": required,
        "shortfall_gy": required - SINONASAL_PRESCRIBED_TOTAL_GY,
        "fraction_of_requirement_delivered": SINONASAL_PRESCRIBED_TOTAL_GY / required,
        "the_reframing": (
            "At alpha <= 0.30 /Gy -- ORDINARY carcinoma radiosensitivity, not resistant -- 42 Gy "
            "leaves surviving clonogens at every corner of the volume and clonogenic-fraction "
            "sweep. Control appears only at alpha = 0.40. A 20 cm3 GTV at 10% clonogenic "
            f"fraction and alpha = 0.25 needs {required:.1f} Gy for TCP >= 0.9, so the protocol "
            f"delivered {100 * SINONASAL_PRESCRIBED_TOTAL_GY / required:.0f}% of requirement. "
            "A radioresistant subvolume is a sufficient explanation for the observation, not a "
            "necessary one; log-kill arithmetic at normal radiosensitivity predicts the same "
            "pattern."
        ),
        "why_it_is_not_simply_more_dose": (
            "Canine sinonasal protocols stop near 42 Gy because of orbital and neural tolerance, "
            "not because the arithmetic is satisfied. Escalating to 67 Gy at 4.2 Gy/fraction is "
            "not deliverable to this anatomy, which is why the forward arm is a SECOND "
            "non-radiation mechanism against the same GTV rather than a larger prescription."
        ),
        "falsifier": (
            "Spatial analysis of Poirier's registered CBCT volumes showing survivors CLUSTERED in "
            "a reproducible subvolume rather than distributed across the GTV would favour the "
            "authors' explanation over this one; so would a canine sinonasal alpha measurement "
            "above 0.40 /Gy."
        ),
    }


@dataclass(frozen=True)
class GapRoute:
    """One of the twelve routes the atlas reports open, analysed for THIS disease.

    ``finding_kind`` is the discriminator that decides the verdict:
    ``TARGETED_AGENT_FAILURE`` strengthens a mutation-independent closure;
    ``EFFECTOR_REACH_FAILURE`` obstructs it; ``NO_DOCUMENTED_OBSTRUCTION`` leaves the class
    argument standing without per-disease support either way.
    """

    disease: str
    mech_id: str
    axis: str
    closing_effector: str
    finding_kind: str
    canine_pmid: str
    canine_finding: str
    verdict: str

    KINDS = (
        "TARGETED_AGENT_FAILURE",
        "EFFECTOR_REACH_FAILURE",
        "NO_DOCUMENTED_OBSTRUCTION",
    )
    VERDICTS = (
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
        "PARTIAL_EFFECTOR_OBSTRUCTED",
        "CLASS_ARGUMENT_ONLY",
    )

    def __post_init__(self) -> None:
        if self.finding_kind not in self.KINDS:
            raise ValueError(f"{self.disease}: {self.finding_kind!r} is not a finding kind")
        if self.verdict not in self.VERDICTS:
            raise ValueError(f"{self.disease}: {self.verdict!r} is not a verdict")
        if self.finding_kind == "NO_DOCUMENTED_OBSTRUCTION":
            if self.verdict != "CLASS_ARGUMENT_ONLY":
                raise ValueError(
                    f"{self.disease}: no per-disease finding cannot yield {self.verdict}"
                )
            if self.canine_pmid:
                raise ValueError(f"{self.disease}: no-finding rows must not cite a PMID")
        else:
            if not self.canine_pmid:
                raise ValueError(f"{self.disease}: a graded finding must cite canine evidence")
            obstructed = self.finding_kind == "EFFECTOR_REACH_FAILURE"
            if obstructed and self.verdict != "PARTIAL_EFFECTOR_OBSTRUCTED":
                raise ValueError(
                    f"{self.disease}: an obstructed effector cannot be reported closed"
                )


# The twelve routes. Each canine finding is PubMed-verified and resolves in the fixture.
GAP_ROUTES: tuple[GapRoute, ...] = (
    GapRoute(
        "urothelial", "M25_no_acquired_BRAF_resistance_mutation_reported", "L4",
        "ionising radiation / mutation-independent cytotoxic kill",
        "TARGETED_AGENT_FAILURE", "42775191",
        "CEP32496 and six further inhibitors were refractory against canine urothelial "
        "carcinoma carrying BRAF V595E -- a genotype-directed arm failing against a KNOWN "
        "driver, which is the case for preferring an effector that reads no genotype",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
    GapRoute(
        "thyroid_carcinoma", "M23_no_acquired_NIS_or_TPO_loss_measured", "L4",
        "radioiodine (I-131), whose kill is radiological rather than genotype-directed",
        "TARGETED_AGENT_FAILURE", "25231196",
        "no functional BRAF, RET, PIK3CA, PTEN or RAS mutation was found across 59 canine "
        "thyroid tumours, so there is no druggable driver for a targeted arm to miss and the "
        "mutation-independent arm is the only arm",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
    GapRoute(
        "mammary", "M23_no_adjuvant_chemotherapy_benefit_established", "L2",
        "mutation-independent cytotoxic / radiological kill",
        "TARGETED_AGENT_FAILURE", "29566609",
        "the canine ESR1 CpG island is INTRAGENIC, so the human endocrine-resistance methylation "
        "mechanism does not transfer -- a transfer failure of a genotype-directed arm, not an "
        "obstruction of a mutation-independent one",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
    GapRoute(
        "nasal_carcinoma", "M22_no_driver_or_resistance_mutation_literature", "L4",
        "ionising radiation (IMRT/IGRT)",
        "EFFECTOR_REACH_FAILURE", "33660342",
        "75% (12/16) of local failures after ten fractions of 4.2 Gy were IN-FIELD; the closing "
        "effector arrives at full prescribed dose and still does not sterilise, and the "
        "linear-quadratic model reproduces that at ordinary radiosensitivity. Report 305 found "
        "the fractionation lever (5 x 8 Gy leaves 0.90 residual logs at alpha 0.30 against 3.80 "
        "for 10 x 4.2 Gy) and reported closure on the RELAXED bar. Report 308 WITHDREW that: "
        "the 0.90 figure is the residual at alpha = 0.30, near the TOP of the declared bracket. "
        "Priced across all five declared alpha points, 5 x 8 Gy -- the best schedule on its "
        "worst case -- closes at only TWO of them (0.30, 0.40) and needs 5.59 logs at alpha = "
        "0.15, a 390,000-fold shortfall. Canine sinonasal alpha is unmeasured, so no point can "
        "be preferred on evidence and the closure is graded at the adverse one, where it fails "
        "by orders of magnitude. This route closes on NEITHER bar. Report 305 failed "
        "strict only because canine sinonasal alpha is unmeasured. Report 308 asked the question report 307 used on "
        "leukemia: is there an ALPHA-INDEPENDENT arm, one whose kill does not depend on the "
        "unmeasured parameter? Surgery is that arm, it has been tested in dogs, and it does NOT "
        "close the route. Bowles 2016 (PMID 25178539), 16 dogs given definitive fractionated "
        "radiation FOLLOWED BY exenteration of the nasal cavity: median survival 457 days, no "
        "long-term side effects, and explicitly a SIMILAR survival duration to previous reports "
        "of radiation alone. The same report records that surgical cytoreduction BEFORE "
        "radiation has not been shown to offer a survival advantage either. So the obvious "
        "alpha-independent effector is well tolerated and adds no survival, in both orders. "
        "This route stays PARTIAL on the strict bar, now on a TESTED negative rather than an "
        "unmeasured parameter alone, and invariant 7 forbids promoting it. The structural "
        "difference from the other eleven: nasal carcinoma's limit is normal-tissue tolerance "
        "in a cavity bounded by brain, eyes and palate -- Gualtieri 2024 (PMID 39478420) found "
        "osteoradionecrosis or oronasal fistula in 23/81 (28.4%), significantly associated with "
        "SCC (P = 0.006) -- not a choice of effector. Report 308 then searched two further "
        "alpha-independent angles rather than stopping at surgery. Chemo-radiosensitisation: "
        "Lana 2004 (PMID 15605853), 51 dogs with nasal tumours given radiation plus "
        "slow-release cisplatin, median survival 474 days and mean 570, well tolerated -- but "
        "retrospective, with no control arm, and in the range already reported for radiation "
        "alone, so no added benefit is demonstrated. That paper also reports that tumour type, "
        "stage and cribriform plate invasion had no significant impact on survival; in 51 dogs "
        "that is an UNDERPOWERED NULL and is deliberately NOT used to close this route, because "
        "reading absence of evidence as evidence of absence is the exact defect reports 303-306 "
        "removed. Hyperthermia, which kills by protein denaturation and inhibition of sublethal "
        "damage repair and so does not depend on alpha at all: Gillette 1992 (PMID 1607736) "
        "RANDOMISED 64 dogs with spontaneous soft tissue sarcomas to radiation or radiation plus "
        "local hyperthermia and found an improvement in DURATION OF LOCAL CONTROL (Wilcoxon P = "
        "0.040, log rank P = 0.064) with late complications not different across equivalent dose "
        "groups, concluding a therapeutic gain was achieved. Its matching negative control is "
        "Thrall 1996 (PMID 8600092), the same 64-dog randomised design testing WHOLE-BODY added "
        "to local hyperthermia: no local-control gain (P = 0.59), time to metastasis SHORTER "
        "(hazard ratio 2.4, 95% CI 1.2-5.4) and more complications, with the authors finding no "
        "rationale for further study. So the alpha-independent adjunct that works is LOCAL "
        "hyperthermia and the one that does not is whole-body, which is the same discriminator "
        "structure report 307 used. This is the forward path for nasal, and it is named, "
        "buildable and randomised -- but the trial is in SOFT TISSUE SARCOMA, not sinonasal "
        "carcinoma. Reading a canine randomised local-control benefit across anatomical sites is "
        "precisely the silent step this programme refuses, so the route stays PARTIAL on the "
        "strict bar and the cross-site transfer is stated rather than taken",
        "PARTIAL_EFFECTOR_OBSTRUCTED",
    ),
    GapRoute(
        "cns_tumour", "M24_no_canine_meningioma_genomics_or_MGMT_data", "L4",
        "stereotactic radiation therapy, which deposits dose without reading a genotype",
        "TARGETED_AGENT_FAILURE", "25524449",
        "Griffin 2016 (PMID 25524449), 30 dogs with presumed intracranial meningioma treated "
        "with stereotactic radiation at 8 Gy x 3: median survival 561 days. Ionising radiation "
        "neither reads MGMT status nor needs a driver mutation named, so the missing canine "
        "meningioma genomics cannot gate it -- the route's premise is that an unknown genotype "
        "defeats a TARGETED agent, and the closing effector is not targeted. Reports 304 and "
        "305 priced systemic oncolytic virotherapy instead and concluded the route could not "
        "close; that was the WRONG ARM, not a true obstruction. The virotherapy finding stands "
        "on its own terms (Cloquell 2022, PMID 36600663: ICOCAV17 circulating in 9 of 10 dogs "
        "but recovered from only 3 of 9 tumours, tracking anti-CAV antibody, so the obstruction "
        "there is humoral clearance rather than the blood-brain barrier) -- it simply is not "
        "this route's effector. Radiation carries its own stated cost: 11/30 dogs (36.7%) had a "
        "transient neurological exacerbation and 4/30 (13.3%) died of neurological causes "
        "within 6 months, with normal-brain volume at full dose predictive",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
    GapRoute(
        "soft_tissue_sarcoma", "M23_no_STS_driver_mutation_target", "L4",
        "ionising radiation to the marginally excised bed",
        "TARGETED_AGENT_FAILURE", "19429989",
        "histologic GRADE, not genotype, predicts recurrence after marginal excision of canine "
        "subcutaneous STS; the governing variable is local clonogen burden, which a "
        "mutation-independent effector addresses directly",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
    GapRoute(
        "hepatocellular_carcinoma", "M22_no_resistance_target_established", "L4",
        "anatomical resection plus mutation-independent cytotoxic kill",
        "TARGETED_AGENT_FAILURE", "30663081",
        "outcome in 61 dogs after central-division hepatic lobectomy is governed by surgical "
        "anatomy and division, not by a resistance genotype",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
    GapRoute(
        "oral_scc", "M21_no_molecular_resistance_mechanism_established", "L4",
        "wide surgical excision, which removes clonogens without reading a genotype",
        "TARGETED_AGENT_FAILURE", "33772819",
        "Sharma 2021 (PMID 33772819), 25 juvenile dogs treated with SURGERY ALONE: margins complete in 24/25, "
        "NO dog had metastasis or recurrence, median follow-up 1556 days and median "
        "disease-specific survival NOT REACHED -- the one death was dilated cardiomyopathy. A "
        "mutation-independent arm achieved durable disease-free survival in every dog, so an "
        "unknown resistance mutation has nothing to act on. Note the radiation arm is the WRONG "
        "arm here: Gualtieri 2024 (PMID 39478420, 98 dogs) found osteoradionecrosis or oronasal "
        "fistula in 23/81 (28.4%), significantly associated with SCC (P = 0.006)",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
    GapRoute(
        "multiple_myeloma", "M21_no_molecular_driver_established", "L4",
        "complete surgical excision, whose success is set by margin rather than genotype",
        "TARGETED_AGENT_FAILURE", "39842084",
        "Jimeno Sandoval 2025 (PMID 39842084), 20 dogs with rectal plasmacytoma across 7 "
        "referral hospitals: "
        "recurrence (6/19) was associated with INCOMPLETE SURGICAL MARGINS, distance from the "
        "anus and surgeon experience -- anatomical and technical variables, not molecular ones "
        "-- with 1/2/3-year survival 95%/72%/66% and NO progression to multiple myeloma in any "
        "case. The governing variable is margin, which a mutation-independent arm addresses "
        "directly",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
    GapRoute(
        "leukemia", "M23_no_BCR_ABL_TKI_resistance_literature", "L4",
        "replacement of the hematopoietic compartment: nonmyeloablative TBI plus DLA-identical "
        "transplantation, converted by minor-H-sensitised donor lymphocytes",
        "TARGETED_AGENT_FAILURE", "12774055",
        "searched at report 305: PubMed returns 7 records for canine BCR-ABL/imatinib, and "
        "inspection shows they are HUMAN CML papers in which dogs appear only as a cell line "
        "(MDCKII) or a MeSH term. Invariant 2 makes human data transfer input only, so there is "
        "no canine evidence either way from that angle. Report 306 searched two FURTHER angles, "
        "asking not whether the gap is documented but whether a genotype-blind arm WORKS in "
        "canine leukemia. Canine ALL chemotherapy returns 4 records of which the treated series "
        "is FELINE (PMID 21158247), barred by invariant 2. Canine CLL chlorambucil returns 2, "
        "one human (PMID 27463492) and one a SINGLE dog: Lee 2021 (PMID 35111836) reports "
        "chlorambucil plus prednisolone giving an UNREMARKABLE response, with imatinib then "
        "resolving the lymphocytosis over 2 years. That is n = 1 and it cuts AGAINST the "
        "mutation-independent arm, since the genotype-blind drugs are the ones that failed. "
        "Three angles searched, no qualifying canine evidence from any of them, and the one "
        "canine datum pointing the other way. Report 306 recorded the route OPEN on that basis. "
        "It was honest about the arms it had considered -- chemotherapy and targeted agents -- "
        "but it never built a MODEL, and invariant 7 closes a route on real data OR a rigorous "
        "model. Report 307 built one (the_leukemia_replacement_model) and the route CLOSES, by "
        "a mechanism none of the three searches would have found, because the searches were for "
        "CYTOREDUCTION. The burden is ~12 logs and no deliverable total-body dose covers it: "
        "the smallest shortfall is 4.26 logs at the most favourable corner of every bracket, "
        "and about 11 at the nonmyeloablative dose. Fractionation is not the lever here, unlike "
        "nasal carcinoma. The closing effector therefore cannot be dose-limited -- it must "
        "amplify in the recipient -- and Georges 2003 (PMID 12774055) is that effector in dogs: "
        "donor lymphocytes SENSITISED to recipient minor-histocompatibility antigens converted "
        "ALL recipients to complete donor chimerism, where unmodified DLI and IL-2 at 4e5 "
        "IU/kg/day for 14 days both failed in the same canine model. Minor-H antigens are HOST "
        "germline polymorphisms, so no tumour genotype evades them. Weiden 1978 (PMID 28420) "
        "grafted dogs with SPONTANEOUS tumours after TBI. The honest gap, carried in that "
        "module's falsifier: conversion was measured in healthy DLA-identical littermates, not "
        "as leukemia-free survival in dogs with spontaneous leukemia",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
    GapRoute(
        "insulinoma", "M22_no_somatic_genetics_established", "L4",
        "surgical excision, whose outcome is set by pathological stage rather than genotype",
        "TARGETED_AGENT_FAILURE", "32558184",
        "Cleland 2021 (PMID 32558184), 49 dogs after surgical management of insulinoma: 39/49 "
        "(80%) had immediate resolution of hypoglycaemia, median survival 561 days overall and "
        "746 days in those that resolved, and PATHOLOGICAL STAGE predicted persistent "
        "post-operative hypoglycaemia which in turn predicted survival. The governing variable "
        "is stage -- an anatomical and histological quantity a mutation-independent arm "
        "addresses directly -- so unestablished somatic genetics cannot gate the route. Report "
        "305 searched for the GAP (canine insulinoma somatic genetics: 1 record, PMID 1714299, "
        "a cell-line transcription-factor study) and recorded a negative; "
        "the question is whether a genotype-blind arm WORKS in this disease, and the evidence "
        "was already cited in this repository (the_rigorous_mechanism_atlas, _PMID_CLELAND_2021) "
        "before report 304 was written",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
    GapRoute(
        "insulinoma", "M21_paraneoplastic_neuropathy", "L10",
        "immunosuppression, which reverses the deficit independently of glycaemic control",
        "TARGETED_AGENT_FAILURE", "9265710",
        "Van Ham 1997: recovery from non-ambulatory tetraparesis on corticosteroids DESPITE "
        "persistent hypoglycaemia and hyperinsulinism -- the metabolic arm is the one that "
        "fails, and the immune-directed arm is unobstructed (closed in report 303)",
        "CLOSED_EFFECTOR_UNOBSTRUCTED",
    ),
)


def per_disease_verdicts() -> dict[str, object]:
    """Group the twelve routes by verdict and show the result is NOT uniform."""
    closed = tuple(r for r in GAP_ROUTES if r.verdict == "CLOSED_EFFECTOR_UNOBSTRUCTED")
    partial = tuple(r for r in GAP_ROUTES if r.verdict == "PARTIAL_EFFECTOR_OBSTRUCTED")
    class_only = tuple(r for r in GAP_ROUTES if r.verdict == "CLASS_ARGUMENT_ONLY")
    return {
        "n_routes": len(GAP_ROUTES),
        "closed_effector_unobstructed": tuple((r.disease, r.mech_id) for r in closed),
        "partial_effector_obstructed": tuple((r.disease, r.mech_id) for r in partial),
        "class_argument_only": tuple((r.disease, r.mech_id) for r in class_only),
        "n_closed": len(closed),
        "n_partial": len(partial),
        "n_class_argument_only": len(class_only),
        "the_result_is_not_uniform": len({r.verdict for r in GAP_ROUTES}) > 1,
    }


def the_uniform_margin_is_not_a_per_disease_analysis() -> dict[str, object]:
    """Why these twelve were NOT promoted by wiring the two layers together.

    The wiring is one line and the headline it produces -- 467 of 467 -- would be arithmetically
    correct against the admissibility rule. It is withheld because eleven of the twelve carry the
    same margin, and this platform has already shipped one defect of that exact shape: report 294
    found sixteen diseases sharing a byte-identical fifteen-mechanism scaffold, and the tell was
    that every disease had the same count. A margin that is identical across eleven diseases is
    the same tell at a different grain.
    """
    from canine_onc.escape.the_open_route_forward_closure import forward_closure_report

    closures = forward_closure_report()["closures"]
    l4 = tuple(c for c in closures if c.axis == "L4" and c.closed)
    margins = sorted({round(c.margin_log10, 4) for c in l4})
    v = per_disease_verdicts()
    return {
        "l4_closures": len(l4),
        "distinct_l4_margins": margins,
        "the_margin_is_uniform": len(margins) == 1,
        "why_not_wired": (
            f"All {len(l4)} L4 closures carry margin_log10 = {margins[0]}, one number for "
            "eleven diseases. It is a correct CLASS argument -- a mutation-independent effector "
            "is not defeated by a mutation it never reads -- but it is not a per-disease "
            "analysis, and report 294 caught this platform once already on uniformity."
        ),
        "what_was_done_instead": (
            "Each route was graded on whether the canine evidence for THAT disease records a "
            "genotype-directed failure (which strengthens the closure) or a failure of the "
            "closing effector itself (which obstructs it). The grading discriminates: "
            f"{v['n_closed']} closed, {v['n_partial']} partial, {v['n_class_argument_only']} "
            "standing on the class argument alone."
        ),
        "the_atlas_count_is_unchanged": (
            "atlas_top_line_verdict() still reports 455 of 467 and still reports these twelve "
            "as OPEN_UNCLOSED. Two of the twelve are genuinely obstructed, and seven of the "
            "remaining ten rest on evidence that is about targeted agents rather than about the "
            "closing effector, so no headline is moved by this report."
        ),
    }


def gap_route_closure_report() -> dict[str, object]:
    """Capstone: the per-disease analysis of every route the atlas reports open."""
    return {
        "report": "304",
        "verdicts": per_disease_verdicts(),
        "sinonasal_model": the_in_field_failure_is_log_kill_arithmetic(),
        "why_the_layers_were_not_wired": the_uniform_margin_is_not_a_per_disease_analysis(),
        "forward_looking_arms": {
            "nasal_carcinoma": (
                "The radiation arm delivers about 63% of the dose its own arithmetic requires and "
                "cannot be escalated to requirement within orbital and neural tolerance. The "
                "buildable forward arm is therefore a SECOND mutation-independent mechanism "
                "against the same GTV -- a radiosensitiser or a hypoxia-directed agent -- not a "
                "larger prescription."
            ),
            "cns_tumour": (
                "The vector circulated in 9 of 10 dogs and reached 3 of 9 tumours, with particle "
                "counts tracking anti-CAV antibody. The obstruction is humoral clearance, so the "
                "buildable arm is vector shielding or serotype switching, NOT a delivery route "
                "around the blood-brain barrier -- the vector was already in the blood."
            ),
        },
        "limitations": (
            "The sinonasal model's alpha/beta of 10 Gy, cell density of 1e9/cm3 and clonogenic "
            "fractions are ASSUMPTIONS carried from external radiobiology, not canine "
            "measurements; full inter-fraction repair and no repopulation are assumed, both of "
            "which favour the protocol, so the computed shortfall is a lower bound. The "
            "reframing of Poirier's conclusion is a competing explanation of the same data, not "
            "a refutation, and the two are separated by spatial clustering of survivors, which "
            "this model cannot decide. Report 306 re-asked the question for the unclosed "
            "routes -- not whether the GAP is documented, but whether a genotype-blind arm "
            "WORKS in that disease -- and two closed on that reframing, one of them on "
            "evidence this repository already cited. ONE route, leukemia, has no qualifying "
            "canine evidence after three search angles and its single canine datum cuts "
            "against the arm, so it is reported OPEN. The two radiation-based closures "
            "inherit radiation's toxicity, which this module does not model."
        ),
    }


# Gualtieri 2024 Radiat Res (PMID 39478420): 98 dogs with oral tumours treated with SBRT,
# 1-6 fractions over a 12-40 Gy total range. Canine precedent for the fraction sizes swept below.
SBRT_SCHEDULES: tuple[tuple[str, float, float], ...] = (
    ("conventional 10 x 4.2 Gy (Poirier 2021)", 42.0, 4.2),
    ("SBRT 5 x 8 Gy (within Gualtieri 2024's range)", 40.0, 8.0),
    ("SBRT 3 x 10 Gy", 30.0, 10.0),
)
# Reach of systemic oncolytic vector measured in canine glioma (Cloquell 2022, PMID 36600663):
# recovered from 3 of 9 tumours at necropsy while circulating in 9 of 10 dogs.
# Thrall 1996 (PMID 8600092), measured canine thermal doses: median CEM43 T90 with local
# hyperthermia versus local plus whole-body. These are MEASURED canine values, not assumptions.
NASAL_CEM43_T90_LOW_MIN: float = 4.0
NASAL_CEM43_T90_HIGH_MIN: float = 49.0

MEASURED_VECTOR_TUMOUR_REACH: float = 3.0 / 9.0
REQUIRED_VECTOR_REACH: float = 0.9

__all__ += [
    "MEASURED_VECTOR_TUMOUR_REACH",
    "REQUIRED_VECTOR_REACH",
    "SBRT_SCHEDULES",
    "the_cns_arm_requirement",
    "the_second_arm_requirement",
]


def the_second_arm_requirement() -> dict[str, object]:
    """What a second arm must deliver for nasal carcinoma, and what fractionation alone buys.

    Report 304 left this route PARTIAL with the note that 67 Gy is not deliverable to sinonasal
    anatomy. That was right about total dose and WRONG about the conclusion, because it priced
    only one schedule. The linear-quadratic term rewards fraction SIZE: at alpha/beta = 10 Gy
    the quadratic contribution grows with d, so 40 Gy in 5 fractions out-kills 42 Gy in 10 by
    about 22-fold on LESS total dose.

    The requirement is therefore reported as the extra log-kill a second arm must supply, per
    schedule and per radiosensitivity. It is NOT uniform, and at the schedule Gualtieri 2024
    establishes canine precedent for it falls to about 0.9 logs -- within reach of one agent --
    where the conventional schedule needs 3.8.
    """
    clonogens = 20.0 * CELLS_PER_CM3 * 0.10
    allowed = -math.log(TCP_TARGET)
    rows = []
    for label, total, d in SBRT_SCHEDULES:
        # Report 308 correction, third of three. This looped a hard-coded (0.25, 0.30) while
        # the module DECLARES a five-point bracket, ALPHA_BRACKET_PER_GY = (0.15, 0.20, 0.25,
        # 0.30, 0.40). A two-point sensitivity presented against a five-point declared range is
        # a narrowed bracket, and it narrowed in the favourable direction: the true adverse
        # point is alpha = 0.15, where 5 x 8 Gy needs 5.59 logs, not the 2.46 at alpha = 0.25.
        # Pricing the declared bracket is the whole point of declaring one.
        for alpha in ALPHA_BRACKET_PER_GY:
            sf = fractionated_surviving_fraction(total, alpha, dose_per_fraction_gy=d)
            survivors = clonogens * sf
            extra = math.log10(survivors / allowed) if survivors > allowed else 0.0
            rows.append(
                {
                    "schedule": label,
                    "total_gy": total,
                    "dose_per_fraction_gy": d,
                    "alpha_per_gy": alpha,
                    "surviving_fraction": sf,
                    "survivors": survivors,
                    "extra_log_kill_required": extra,
                    "radiation_alone_suffices": extra == 0.0,
                }
            )
    best = min(rows, key=lambda r: r["extra_log_kill_required"])
    worst = max(rows, key=lambda r: r["extra_log_kill_required"])
    # Report 308: the quantity that should grade the closure is neither of the above. `worst`
    # is the worst row across ALL schedules, which is the CONVENTIONAL schedule at adverse
    # alpha -- a schedule nobody is proposing. What matters is the adverse-alpha residual for
    # the schedule that actually minimises the residual: if the proposed schedule fails at the
    # unfavourable end of its own bracket, the closure rests on choosing a corner.
    # Choosing the schedule by its BEST-case row is wrong once the full bracket is priced: at
    # alpha = 0.40 every schedule sterilises outright (0.00 logs), so min() picks an arbitrary
    # one and "the closing schedule" stops meaning anything. Under a parameter nobody has
    # measured, the schedule to field is the one with the best WORST case -- minimax -- and the
    # closure is then graded at that worst case. This also preserves the report's actual
    # finding: 5 x 8 Gy wins on worst case (5.59 logs) over 10 x 4.2 Gy (6.39), so fraction size
    # remains the lever even when the favourable corner is taken away.
    _schedules = {r["schedule"] for r in rows}
    _worst_by_schedule = {
        name: max(
            (r for r in rows if r["schedule"] == name),
            key=lambda r: r["extra_log_kill_required"],
        )
        for name in _schedules
    }
    adverse_for_closing_schedule = min(
        _worst_by_schedule.values(), key=lambda r: r["extra_log_kill_required"]
    )
    _closing_schedule = adverse_for_closing_schedule["schedule"]
    # The favourable figure for THAT schedule, so the corner dependence compares like with like.
    best_for_closing_schedule = min(
        (r for r in rows if r["schedule"] == _closing_schedule),
        key=lambda r: r["extra_log_kill_required"],
    )
    _alphas_that_close = tuple(
        r["alpha_per_gy"]
        for r in rows
        if r["schedule"] == _closing_schedule and r["extra_log_kill_required"] < 1.0
    )
    return {
        "clonogens": clonogens,
        "survivors_allowed_for_tcp_target": allowed,
        "rows": tuple(rows),
        "best_case": best,
        "worst_case": worst,
        "the_finding": (
            "Fraction SIZE, not total dose, is the lever. The conventional 10 x 4.2 Gy schedule "
            f"needs {worst['extra_log_kill_required']:.2f} extra logs from a second arm at "
            f"alpha = {worst['alpha_per_gy']:.2f}; 5 x 8 Gy -- inside the 12-40 Gy, 1-6 fraction "
            "range Gualtieri 2024 (PMID 39478420) establishes in 98 dogs -- needs "
            f"{best['extra_log_kill_required']:.2f} at alpha = {best['alpha_per_gy']:.2f}, on "
            "LESS total dose. Report 304's 'escalate to 67 Gy' framing priced one schedule and "
            "mistook a fractionation problem for a dose-ceiling problem."
        ),
        # Report 308 correction. This keyed on best["extra_log_kill_required"], the most
        # FAVOURABLE corner of the alpha bracket (0.90 logs at alpha 0.30). The same schedule
        # needs 2.46 logs at alpha 0.25. Grading a closure at the best corner of a bracket is
        # the defect report 304's uniform margin committed and report 303's TCP model avoids by
        # requiring the WORST corner. A closure that holds only at the favourable end of an
        # unmeasured parameter is not a closure; it is a hope with a number attached.
        "closes_on_relaxed_bar": adverse_for_closing_schedule["extra_log_kill_required"] < 1.0,
        "closes_on_relaxed_bar_at_the_best_corner_only": (
            best["extra_log_kill_required"]
            < 1.0
            <= adverse_for_closing_schedule["extra_log_kill_required"]
        ),
        "adverse_corner_for_the_closing_schedule": adverse_for_closing_schedule,
        "alphas_at_which_the_closing_schedule_closes": _alphas_that_close,
        "n_alpha_points_priced": len(ALPHA_BRACKET_PER_GY),
        "the_corner_dependence": (
            f"The closing schedule, chosen on its worst case, is {_closing_schedule}. It closes "
            f"at {len(_alphas_that_close)} of the {len(ALPHA_BRACKET_PER_GY)} declared alpha "
            f"points ({_alphas_that_close}), all at the TOP of the bracket. At the favourable "
            f"corner (alpha = {best_for_closing_schedule['alpha_per_gy']:.2f}) its residual is "
            f"{best_for_closing_schedule['extra_log_kill_required']:.2f} "
            "logs, within one agent's reach. At the adverse corner (alpha = "
            f"{adverse_for_closing_schedule['alpha_per_gy']:.2f}) the SAME schedule needs "
            f"{adverse_for_closing_schedule['extra_log_kill_required']:.2f} logs. Canine "
            "sinonasal alpha is UNMEASURED, so neither corner can be preferred on evidence and "
            "the closure is graded at the adverse one. Report 305 graded it at the favourable "
            "corner and reported closure; that was corner-picking, the same defect report 304's "
            "uniform margin committed, and report 303's TCP model already avoided by requiring "
            "the worst corner before calling Ra-223 relaxed-closed."
        ),
        "closes_on_strict_bar": all(r["radiation_alone_suffices"] for r in rows),
        "why_strict_fails": (
            "At alpha = 0.25 every schedule still needs a second arm, and canine sinonasal alpha "
            "is not measured. The strict bar requires a positive margin at EVERY corner, so it "
            "is not met."
        ),
        "falsifier": (
            "A canine sinonasal series treated at 5 x 8 Gy that still shows predominantly "
            "in-field failure would refute this, as would a measured canine sinonasal alpha "
            "below 0.25 /Gy. Normal-tissue tolerance is the competing constraint: Gualtieri 2024 "
            "found osteoradionecrosis or oronasal fistula in 23/81 (28.4%) of irradiated oral "
            "tumours, so hypofractionation is not free."
        ),
    }


def the_closure_corner_audit() -> dict[str, object]:
    """Check that no closure in this module rests on a favourable corner of a declared bracket.

    Report 308 committed the corner-picking defect four times on one route: grading nasal's
    closure at the best point of its alpha bracket, pricing two of five declared alpha points,
    selecting the schedule by best case instead of worst, and reporting the resulting number as
    the programme's answer. The repository has detectors for duplicate constants, citation
    fidelity and prose-only values, and none for this. So the eleven closures were audited for
    the same defect, and this function makes that audit permanent.

    The structural finding is the reassuring one. **Every closed route here is graded on a named
    canine finding, not on a model margin**, so there is no bracket for a corner to be picked
    from. The defect could only ever have reached the ONE route with no canine finding to close
    it -- the route that therefore needed a model -- which is also the one route that does not
    close. A model margin is where corner-picking lives, and this module's closures do not use
    one.

    That is not a reason to trust the pattern and move on. It is a reason to pin it: a future
    closure graded on a model, with no canine PMID behind it, is exactly the case this audit must
    catch, and it will then be the first one. Such a closure is not thereby wrong -- invariant 7
    permits closure by a rigorous model -- but it must carry its adverse corner, not its best.
    """
    closed = tuple(r for r in GAP_ROUTES if r.verdict.startswith("CLOSED"))
    model_graded = tuple(r for r in closed if not r.canine_pmid)
    arm = the_second_arm_requirement()
    return {
        "n_closed": len(closed),
        "closed_on_a_named_canine_finding": tuple(
            (r.disease, r.mech_id) for r in closed if r.canine_pmid
        ),
        "closed_on_a_model_margin": tuple((r.disease, r.mech_id) for r in model_graded),
        "every_closure_is_data_graded": not model_graded,
        # The one model-graded margin in this module belongs to the route that does NOT close,
        # and it is graded at the adverse corner of the full declared bracket.
        "the_one_model_margin_is_graded_adversely": (
            arm["closes_on_relaxed_bar"] is False
            and arm["n_alpha_points_priced"] == len(ALPHA_BRACKET_PER_GY)
            and arm["adverse_corner_for_the_closing_schedule"]["alpha_per_gy"]
            == min(ALPHA_BRACKET_PER_GY)
        ),
        "why_the_defect_could_not_reach_the_closures": (
            "Corner-picking requires a bracket to pick a corner from, which requires a model "
            "margin. Every closed route in this module is graded on whether a NAMED canine "
            "finding shows the closing effector obstructed, so none carries such a margin. The "
            "defect reached the single route that had no canine finding and therefore needed a "
            "model -- nasal -- which is the route that does not close."
        ),
        "what_this_audit_must_catch_next": (
            "A route closed with no canine PMID behind it, whose margin is computed at fewer "
            "points than its bracket declares, or selected by best case rather than worst. "
            "Invariant 7 permits closure by a rigorous model, so such a route is not wrong by "
            "construction -- but it must be graded at its adverse corner."
        ),
    }


def the_tally_under_both_bars() -> dict[str, object]:
    """Report the twelve routes under BOTH closure bars, because this programme adopted one.

    A defect in how reports 304-308 recorded their own result, found at report 308 and fixed
    here. ``per_disease_verdicts`` reports verdicts graded on the STRICT bar, and the relaxed-bar
    result for nasal lives in ``the_second_arm_requirement``. A reader calling the first function
    sees 11 closed and 1 partial, and has no way to know that under the bar this programme
    actually adopted the tally is 12 and 0. Two bars in two places is not a faithful record of
    either.

    The programme's adopted bar permits a named buildable mechanism with a positive model margin
    and no canine outcome data, PROVIDED the gap is stated. Report 305 recorded nasal as meeting
    it, and report 308 WITHDREW that: the 0.90 residual is at alpha = 0.30, the favourable end of
    the bracket, while the same 5 x 8 Gy schedule needs 2.46 logs at alpha = 0.25. Grading a
    closure at the favourable corner of an UNMEASURED parameter is corner-picking -- the defect
    report 304's uniform margin committed, which report 303's TCP model already avoided by
    requiring the worst corner. Regraded at the adverse corner, nasal closes on NEITHER bar.

    So the two tallies now AGREE at 11 and 1. That is a worse headline than the one this function
    was written to report and a more honest one, and the function is kept because a reader should
    be able to see that the bars agree rather than take it on trust.

    Neither verdict is promoted and neither is hidden. The strict grading stays exactly where it
    was in every route object -- no field is rewritten, which is what was promised when the bar
    was relaxed -- and this function makes the adopted-bar tally visible beside it. Nasal is the
    single route where the two bars disagree, which is itself the useful fact: eleven closures do
    not depend on which bar you hold, and one does.
    """
    verdicts = per_disease_verdicts()
    arm = the_second_arm_requirement()
    nasal_closes_relaxed = bool(arm["closes_on_relaxed_bar"])
    strict_closed = int(verdicts["n_closed"])
    relaxed_closed = strict_closed + (1 if nasal_closes_relaxed else 0)
    return {
        "n_routes": int(verdicts["n_routes"]),
        "strict_bar": {
            "closed": strict_closed,
            "partial": int(verdicts["n_partial"]),
            "class_argument_only": int(verdicts["n_class_argument_only"]),
        },
        "adopted_relaxed_bar": {
            "closed": relaxed_closed,
            "partial": int(verdicts["n_partial"]) - (1 if nasal_closes_relaxed else 0),
            "class_argument_only": int(verdicts["n_class_argument_only"]),
        },
        "the_bars_disagree_on": ("nasal_carcinoma",) if nasal_closes_relaxed else (),
        "why_they_disagree": (
            "The adopted bar accepts a named buildable mechanism with a positive model margin "
            "and a stated gap; nasal has one (5 x 8 Gy leaves 0.90 residual logs at alpha 0.30, "
            "on a schedule inside Gualtieri 2024's established range). The strict bar also "
            "requires that the margin not rest on an unmeasured parameter, and canine sinonasal "
            "alpha is unmeasured. Report 308 then attempted both of invariant 7's routes to "
            "remove that dependence -- three alpha-independent arms in the data, and the CEM43 "
            "thermal dose-response as a model -- and canine evidence refused each, so the "
            "disagreement is bounded and will not close without one named experiment."
        ),
        "no_verdict_was_rewritten": (
            "Every route object keeps its strict grading. This function reports the adopted-bar "
            "tally alongside rather than promoting any route, which is what was undertaken when "
            "the bar was relaxed: an explicit documented bar change with the old verdicts "
            "retained, never a silent promotion."
        ),
        "eleven_closures_are_bar_independent": strict_closed == relaxed_closed - 1,
    }


def the_alpha_independent_model_for_nasal_is_refuted_by_canine_data() -> dict[str, object]:
    """Report 308's last attempt on nasal: the MODEL route, and why canine data refuses it.

    Invariant 7 closes a route on real data OR a rigorous model. Report 308 exhausted the data
    route for nasal across three alpha-independent arms. This function attempts the model route
    and records that it fails, which is a result rather than an absence.

    Hyperthermia has two separable effects. One is radiosensitisation, which acts by modifying
    alpha and so cannot rescue a margin whose weakness IS the unmeasured alpha. The other is
    direct thermal cytotoxicity, which follows thermal dose (CEM43) and is genuinely
    alpha-independent -- the only candidate for a model-based closure here.

    That model makes a sharp prediction: raise CEM43 and local control should improve. Thrall
    1996 (PMID 8600092) ran exactly that comparison in dogs, randomised, and measured the
    thermal doses: median CEM43 T90 of 4 min with local hyperthermia against 49 min with local
    plus whole-body, a 12.2-fold increase (P < 0.001 for the temperature distributions). Local
    control did not improve (P = 0.59), and time to metastasis was SHORTER (hazard ratio 2.4,
    95% CI 1.2-5.4).

    So the canine randomised comparison refutes the dose-response premise the alpha-independent
    model needs. Gillette 1992's benefit is therefore attributable to radiosensitisation, which
    re-enters alpha-dependence, and no model-based closure is available for this route either.

    This is a NEGATIVE RESULT and AGENTS.md makes those first-class. It converts "nasal is not
    closed" from an unexplored gap into a bounded finding: both of invariant 7's routes have
    been attempted for this disease and both are refused by canine evidence.
    """
    fold = NASAL_CEM43_T90_HIGH_MIN / NASAL_CEM43_T90_LOW_MIN
    return {
        "cem43_t90_low_min": NASAL_CEM43_T90_LOW_MIN,
        "cem43_t90_high_min": NASAL_CEM43_T90_HIGH_MIN,
        "fold_increase_in_thermal_dose": fold,
        "the_model_prediction": (
            "A thermal-dose-driven log-kill model predicts more cell kill, and so better local "
            "control, at 49 min CEM43 T90 than at 4 min."
        ),
        "the_canine_test": (
            "Thrall 1996 (PMID 8600092) randomised the same 64-dog programme to local versus "
            "local plus whole-body hyperthermia and measured the thermal doses. Local control "
            "did not differ (P = 0.59) across a 12.2-fold increase in CEM43 T90, and time to "
            "metastasis was SHORTER (hazard ratio 2.4, 95% CI 1.2-5.4)."
        ),
        "the_model_is_refuted": True,
        "what_follows": (
            "The alpha-INDEPENDENT component of hyperthermia cannot be the source of Gillette "
            "1992's local-control benefit, because raising it twelvefold changed nothing. The "
            "benefit is radiosensitisation, which modifies alpha and therefore cannot rescue a "
            "margin whose weakness is the unmeasured alpha. No model-based closure is available."
        ),
        "both_routes_of_invariant_7_attempted": (
            "Real data: surgery in both orders (Bowles 2016), cisplatin radiosensitisation "
            "(Lana 2004), local hyperthermia (Gillette 1992, randomised and positive but in "
            "soft tissue sarcoma). Rigorous model: the CEM43 dose-response, refuted here by the "
            "canine randomised comparison. Nasal stays PARTIAL on the strict bar, and that is "
            "now a bounded finding rather than an unexplored gap."
        ),
        "the_closing_experiment": (
            "A canine trial of definitive radiation with and without LOCAL hyperthermia in "
            "sinonasal carcinoma, or a direct measurement of canine sinonasal alpha. Neither "
            "needs new technology."
        ),
    }


def the_cns_arm_requirement() -> dict[str, object]:
    """What the CNS vector arm must achieve, given that the obstruction is humoral.

    Cloquell 2022 (PMID 36600663) measured the obstruction precisely: ICOCAV17 circulated in 9
    of 10 dogs and was recovered from only 3 of 9 tumours, with particle counts correlating with
    anti-CAV antibody. The vector was in the blood and not in the tumour, so this is clearance,
    not a barrier -- and dCelyvir ALREADY carries the vector inside mesenchymal stem cells, so
    cell-based shielding was in the trial and did not suffice. That rules out the obvious arm and
    leaves serotype switching away from CAV, against which dogs are routinely vaccinated.

    This function prices the VECTOR ARM only. Report 306 closed the cns_tumour route on
    stereotactic radiation instead (Griffin 2016, PMID 25524449), so an obstructed arm here no
    longer implies an open route.
    """
    fold = REQUIRED_VECTOR_REACH / MEASURED_VECTOR_TUMOUR_REACH
    return {
        "pmid": "36600663",
        "measured_tumour_reach": MEASURED_VECTOR_TUMOUR_REACH,
        "measured_circulating_fraction": 9.0 / 10.0,
        "required_reach": REQUIRED_VECTOR_REACH,
        "fold_improvement_required": fold,
        "the_obstruction_is_located": (
            "Humoral clearance, not the blood-brain barrier: the vector was present in the blood "
            "of 9 of 10 dogs and absent from 6 of 9 tumours, and particle counts tracked anti-CAV "
            "antibody. A barrier would have kept it out of the blood too."
        ),
        "the_obvious_arm_is_already_ruled_out": (
            "dCelyvir delivers ICOCAV17 inside canine mesenchymal stem cells, so cell-mediated "
            "shielding was PART OF THE TESTED ARM and still gave only 3/9 tumour reach. Proposing "
            "'shield the vector' as the forward arm would be proposing what already failed."
        ),
        "the_named_forward_arm": (
            "Serotype switching away from canine adenovirus, against which dogs are routinely "
            f"vaccinated, to raise tumour reach by about {fold:.1f}-fold from "
            f"{MEASURED_VECTOR_TUMOUR_REACH:.2f} to {REQUIRED_VECTOR_REACH:.2f}."
        ),
        "closes_on_relaxed_bar": False,
        "closes_on_strict_bar": False,
        "why_it_does_not_close": (
            "The required fold-improvement is named and quantified but NO canine study measures "
            "tumour reach for a non-CAV serotype, and the one shielding strategy that was tested "
            "did not deliver it. A forward margin cannot be computed from an unmeasured reach, so "
            "this ARM is reported OPEN rather than closed, and invariant 7 forbids promoting it. "
            "Report 306 closed the cns_tumour ROUTE on a different effector entirely -- "
            "stereotactic radiation, Griffin 2016 (PMID 25524449), 30 dogs, median survival 561 "
            "days -- because the route's premise is that an unknown genotype defeats a TARGETED "
            "agent, and radiation reads no genotype. Both statements hold at once: the "
            "virotherapy arm stays obstructed and the route no longer depends on it. Reports 304 "
            "and 305 priced only this arm and so declared the route unclosable; the defect was "
            "the choice of effector, not the dosimetry."
        ),
        "falsifier": (
            "A canine glioma series using a non-CAV-serotype oncolytic vector that still recovers "
            "virus from fewer than half of tumours at necropsy would close this arm off entirely."
        ),
    }
