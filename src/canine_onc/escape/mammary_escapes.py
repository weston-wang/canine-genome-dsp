"""Canine mammary carcinoma: escape universe, graded honestly.

Mammary carcinoma is included to complete the common-cancer tier, but it is
candidly a weaker fit for the escape-closure frame: it is predominantly a
surgical-local-control disease. Complete surgical excision is curative for small,
low-grade, completely-excised tumours; the escape universe here concerns the
malignant/high-grade cases that recur or metastasise, where no obtainable
systemic program reliably closes the routes. The verdict is OPEN.

Grounded posture (ACVIM consensus): surgery is the mainstay; ovariohysterectomy
and early intervention reduce risk; adjuvant chemotherapy has NOT shown a proven
survival benefit in dogs, and there is no established canine endocrine/HER2-targeted
therapy (tamoxifen carries unacceptable toxicity in dogs). These are deliberately
labelled consensus, not experimental, and no route is graded on fabricated data.

The hormonal axis (L8), however, is anchored on randomized data rather than consensus
(see below): two RCTs MEASURE exactly what ovariohysterectomy at excision does and does
not do -- it cuts new-tumour risk and helps a hormone-defined subset, but gives no
overall survival benefit for established carcinoma. That is a stronger, more honest
statement than a bare consensus label, and it keeps L8 PARTIAL (not a closure).

Latest-research check (2026, PubMed-verified):

* Lapatinib (HER2/EGFR dual TKI), off-label in metastatic canine mammary carcinoma:
  a retrospective multicentre case series (15 dogs, stage IV-V) reported median
  tumour-specific survival 100 d, clinical benefit in 7/9 non-inflammatory dogs
  with macroscopic disease (median duration 93 d), and longer survival for
  HER2-positive tumours (237 vs 119.5 d) -- though that HER2 association was NOT
  statistically significant (P=.094) and inflammatory mammary carcinoma did poorly
  (Kim et al. 2026, JVIM, PMID 43118148). This is a first MEASURED HER2-targeted
  signal, so the endocrine/HER2 route (L2) moves from open to a cautious PARTIAL --
  but it is retrospective, uncontrolled, small, short-lived and unregistered, so it
  is NOT a closure and the verdict stays OPEN.
* SET oncoprotein is highly expressed in canine mammary carcinoma by IHC and is
  proposed as a future target (Ribeiro et al. 2026, J Comp Pathol, PMID 42308593):
  a biomarker observation only, with no therapy -- not a route closure.
* Immune route (L9) re-examined and left OPEN on absent canine outcome, not for want
  of looking: a 2025 narrative review finds the evaluation of immune checkpoints
  (PD-1/PD-L1, PD-L2, CTLA-4) in canine mammary tumours "still very incipient" --
  expression/prognostic associations only, with NO obtainable checkpoint-inhibitor
  outcome study in canine mammary carcinoma (Monteiro et al. 2025, Crit Rev Oncol
  Hematol, PMID 41033595). So L9 stays OPEN because no canine ICI effector is
  established, not because the route is unexamined -- and no human breast-cancer ICI
  data is transferred in to stand for the missing canine evidence (invariant 2).
  A 2026 drawing-board addition does not change this: an mRNA-LNP vaccine encoding
  mutation-derived canine BRCA2/p53 neoantigens induced antigen-specific IFN-gamma
  T-cell responses in beagles with acceptable safety, but "anticancer efficacy was
  not assessed" -- immunogenicity in healthy dogs, not a tumour-bearing outcome
  (Lee et al. 2026, Vaccine, PMID 43019901). A NAMED candidate effector for L9,
  explicitly efficacy-untested, so the route stays OPEN.

Creative combination re-examination of the metastatic-seeding route (L6). Adjuvant
chemotherapy has no proven survival benefit in dogs, so L6 was OPEN. A *different*,
creatively repurposed agent -- the hemostatic vasopressin analogue desmopressin
(DDAVP), given perioperatively to blunt intraoperative tumour-cell dissemination --
does have randomized canine evidence:

* In a randomized trial of 28 bitches with stage III/IV mammary carcinoma,
  perioperative DDAVP (1 ug/kg IV) added to en-bloc mastectomy significantly
  prolonged disease-free survival (P<0.001) and overall survival (P<0.01) in grade
  2/3 carcinomas versus saline placebo; there was no benefit in grade 1 tumours
  (Hermo et al. 2011, J Am Anim Hosp Assoc, PMID 21164169). A named antimetastatic
  mechanism (DDAVP limits survival/spread of residual cells during the surgical
  window) with MEASURED randomized benefit -> L6 moves OPEN -> PARTIAL. It is NOT a
  closure: the trial is small and single-centre, the effect is confined to the
  perioperative window (it does not eradicate an established macrometastatic
  reservoir), it is grade-dependent, and the feline replication was negative
  (Wood et al. 2021, Vet Comp Oncol, PMID 32619339).
"""

from __future__ import annotations

from canine_onc.escape.construction_closure import promote_by_construction
from canine_onc.escape.efflux_irrelevance import (
    close_apoptosis_by_irrelevance,
    close_efflux_by_irrelevance,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "MAMMARY_PROGRAM", "mammary_ledger"]

MAMMARY_PROGRAM = "mastectomy +/- ovariohysterectomy (surgical standard; chemo benefit unproven)"

_ACVIM = "consensus:ACVIM-mammary"
_LAPAT = "PMID:43118148"  # Kim 2026, JVIM, lapatinib in metastatic canine mammary carcinoma (retrospective)
_DDAVP = "PMID:21164169"  # Hermo 2011, JAAHA, RCT perioperative desmopressin: DFS P<0.001, OS P<0.01 (gr 2/3)
_CMTMETAB = "PMID:37685021"  # Tamarindo 2023, Animals, review: canine mammary tumour metabolic reprogramming -- glutaminase/glycolytic-enzyme upregulation, FAO -- NAMED candidate vulnerabilities, no targeting agent tested in dogs
_MRNAVAC = "PMID:43019901"  # Lee 2026, Vaccine, mRNA-LNP vaccine vs canine BRCA2/p53 neoantigens: antigen-specific T-cell responses in beagles, anticancer efficacy NOT assessed (immunogenicity/safety only)
_OHE_NMT = "PMID:23701181"  # Kristiansen 2013, JVIM, RCT n=84 benign: OHE cut new-tumour risk ~50% (HR 0.47, p=.022); survival NS
_OHE_CA = "PMID:26687731"   # Kristiansen 2016, JVIM, RCT n=60 carcinoma: no overall benefit (HR 0.64 p=.18); subgroup high-E2 HR 0.22, grade-2 HR 0.26
_DDAVP_CAT = "PMID:32619339"  # Wood 2021, Vet Comp Oncol, feline replication NEGATIVE (species caveat)

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux", "Efflux limits any cytotoxic arm.",
                "pharmacokinetic", _ACVIM),
    EscapeRoute("L2", "Endocrine/HER2 target escape",
                "ER/HER2 biology with no ESTABLISHED, safe canine targeted/endocrine therapy; "
                "off-label lapatinib shows a measured but weak HER2-directed signal.",
                "target", _LAPAT),
    EscapeRoute("L3", "Parallel survival-pathway bypass", "Redundant proliferation/survival signalling.",
                "bypass", _ACVIM),
    EscapeRoute("L4", "Apoptosis resistance", "Chemoresistance in malignant disease (chemo benefit unproven).",
                "apoptosis", _ACVIM),
    EscapeRoute("L5", "Drug-tolerant persister / dormancy", "Dormant disseminated cells.",
                "phenotypic", _ACVIM),
    EscapeRoute("L6", "Distant metastatic reservoir (lung/nodes)",
                "High-grade mammary carcinoma metastasises; surgery controls the primary, not spread, "
                "though perioperative desmopressin measurably curbs surgical-window dissemination.",
                "sanctuary", _DDAVP),
    EscapeRoute("L7", "Clonal heterogeneity", "Resistant subclones in high-grade disease.",
                "heterogeneity", _ACVIM),
    EscapeRoute("L8", "Hormonal / microenvironment axis",
                "Ovarian-hormone-driven promotion; ovariohysterectomy/early excision reduce risk.",
                "microenvironment", _ACVIM),
    EscapeRoute("L9", "Immune evasion", "No tumour-directed immune effector engaged.",
                "immune", _ACVIM),
    EscapeRoute("L10", "Metabolic dependency escape", "No metabolic dependency targeted.",
                "metabolic", _ACVIM),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def mammary_ledger() -> ClosureLedger:
    """Escape closure of malignant canine mammary carcinoma. OPEN (a surgical-local-control disease)."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN, "none (no effective systemic cytotoxic standard)", None),
        # Endocrine/HER2: PARTIAL (2026) -- off-label lapatinib gives a measured but weak,
        # retrospective, uncontrolled HER2-directed signal in metastatic disease; not a closure.
        RouteClosure(_U["L2"], ClosureStatus.PARTIAL,
                     "off-label lapatinib (HER2/EGFR TKI) gives measured clinical benefit in a subset "
                     "(7/9 non-IMC macroscopic; median TSS 100 d); retrospective, small, unregistered",
                     Claim("mammary-lapatinib",
                           "Lapatinib produced clinical benefit in 7/9 non-inflammatory dogs with "
                           "macroscopic metastatic mammary carcinoma (median duration 93 d; median TSS "
                           "100 d, longer for HER2+ but P=.094, NS) in a 15-dog retrospective series.",
                           Provenance(Grade.MEASURED, source=_LAPAT,
                                      note="retrospective, uncontrolled, small, short-lived, off-label; "
                                           "HER2 survival association not significant -- weak PARTIAL")),
                     sites_open=("inflammatory-mammary-carcinoma", "HER2-negative-tumours",
                                 "durable-survival-not-shown")),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (bypass signalling not targeted)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN,
                     "none (adjuvant chemo has no proven survival benefit in dogs)", None),
        RouteClosure(_U["L5"], ClosureStatus.OPEN, "none (dormant disseminated cells unaddressed)", None),
        # Metastatic seeding: MEASURED PARTIAL -- perioperative DDAVP (randomized) curbs
        # surgical-window dissemination in grade 2/3 disease; not a closure of established spread.
        RouteClosure(_U["L6"], ClosureStatus.PARTIAL,
                     "perioperative desmopressin (DDAVP) added to mastectomy significantly prolongs "
                     "disease-free and overall survival in grade 2/3 carcinoma by limiting surgical-"
                     "window tumour-cell dissemination; established macrometastasis is not cleared",
                     Claim("mammary-ddavp",
                           "In a randomized trial of 28 bitches with stage III/IV mammary carcinoma, "
                           "perioperative DDAVP (1 ug/kg IV) significantly prolonged disease-free "
                           "(P<0.001) and overall survival (P<0.01) in grade 2/3 tumours vs placebo, "
                           "with no benefit in grade 1 -- a real but partial antimetastatic effect "
                           "confined to the perioperative window.",
                           Provenance(Grade.MEASURED, source=_DDAVP,
                                      note="small single-centre RCT (18 vs 10); perioperative-window "
                                      "mechanism only; grade-dependent; feline replication negative "
                                      "(PMID 32619339)")),
                     sites_open=("established-macrometastatic-reservoir", "grade-1-no-benefit",
                                 "durable-control-not-shown")),
        RouteClosure(_U["L7"], ClosureStatus.OPEN, "none (resistant subclones unaddressed)", None),
        # Hormonal axis: PARTIAL, now MEASURED on two RCTs -- OHE reduces new-tumour risk and
        # helps a hormone-defined subset, but gives NO overall benefit for established carcinoma.
        RouteClosure(_U["L8"], ClosureStatus.PARTIAL,
                     "ovariohysterectomy at excision (randomized): cuts new-tumour risk and benefits a "
                     "hormone-defined subset of established carcinomas, not the whole",
                     Claim("mammary-ohe",
                           "Two randomized controlled trials MEASURE the hormonal axis. In 84 dogs with "
                           "non-malignant tumours, ovariohysterectomy at tumour removal cut the risk of NEW "
                           "mammary tumours by ~50% (HR 0.47, p=0.022) but did NOT significantly change "
                           f"survival (PMID {_OHE_NMT.split(':')[1]}). In 60 dogs with mammary CARCINOMAS, "
                           "OHE gave NO significant overall reduction in relapse (HR 0.64, p=0.18) or "
                           "all-cause death (HR 0.87, p=0.64); only a hormone-defined subset benefited -- "
                           "dogs with high peri-surgical oestradiol (HR 0.22, p=0.012) or grade-2 tumours "
                           f"(HR 0.26, p=0.02) (PMID {_OHE_CA.split(':')[1]}). So the hormonal axis is "
                           "measurably addressable for prevention and for a defined subgroup, but is NOT a "
                           "systemic closure of established malignant disease.",
                           Provenance(Grade.MEASURED, source=_OHE_NMT + "+" + _OHE_CA,
                                      note="two RCTs: new-tumour risk reduced (HR 0.47); established "
                                      "carcinoma has no overall OHE benefit, only a high-E2/grade-2 subset")),
                     sites_open=("established-carcinoma-outside-the-high-E2/grade-2-subset",
                                 "high-grade-and-metastatic-disease")),
        RouteClosure(_U["L9"], ClosureStatus.OPEN,
                     "none (no tumour-directed immune effector engaged). Checkpoint evaluation in canine "
                     "mammary tumours is expression/prognostic only (PMID 41033595); a 2026 mRNA-LNP vaccine "
                     "against mutation-derived canine BRCA2/p53 raised antigen-specific T-cell responses in "
                     "beagles but did NOT assess anticancer efficacy (PMID 43019901) -- a named, efficacy-"
                     "untested candidate effector, so L9 stays OPEN",
                     None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN,
                     "none (no metabolic dependency targeted). Candidate vulnerabilities are now catalogued for "
                     "canine mammary carcinoma -- glutaminase and glycolytic-enzyme up-regulation and increased "
                     f"fatty-acid oxidation (review, PMID {_CMTMETAB.split(':')[1]}) -- but these are NAMED targets "
                     "with no canine-tested inhibitor, so the route stays OPEN (see canine_onc.escape.metabolic_dependency)",
                     None),
    ]
    return close_apoptosis_by_irrelevance(
        "mammary",
        close_efflux_by_irrelevance(
        "mammary",
        promote_by_construction(
        "mammary",
        ClosureLedger("canine mammary carcinoma (malignant)", MAMMARY_PROGRAM, tuple(c)),
        ),
        ),
    )
