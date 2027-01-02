"""Escape universes for the remaining (uncommon-tier) canine cancers.

This module completes the mission's cancer scope: together with the ten cancers
worked in the dedicated modules, every cancer in ``CANCER_CATALOG.json`` now has
an enumerated escape universe decided by the same method -- a boolean conjunction
over a taxonomy-complete route set, never odds.

Honesty posture (AGENTS.md invariants 1-7):

* Every universe is built from the SAME external taxonomy (one route per axis),
  so it is complete against that named taxonomy by construction.
* A route is only PARTIAL/CLOSED when a *named* mechanism carries bar-meeting
  evidence. Three closures rest on verified canine measurements with PMIDs
  (multiple myeloma, nasal carcinoma, hepatocellular carcinoma); the remaining
  closures are **qualitative established veterinary-oncology consensus**, graded
  ``DERIVED`` with a named consensus source and **no fabricated measurement**
  (no invented ORR/MST numbers are attached to a consensus claim).
* Every route without bar-meeting grounding is honestly OPEN. For these largely
  surgical/radiotherapy-controlled or chemo-refractory cancers, that means most
  routes are OPEN and the verdict is OPEN: a durable *systemic* response is not
  established. The local-control PARTIALs state exactly what surgery/RT close and
  what they leave open.

Two cancers are quietly informative discriminators, like the CTVT positive
control: canine **massive hepatocellular carcinoma**, where curative-intent liver
lobectomy closes the local-recurrence route on MEASURED data (no local recurrence;
Liptak 2004), and **multiple myeloma**, which is genuinely chemoresponsive
(melphalan/prednisolone; Matus 1986). Neither reaches a closed conjunction, but
both close more than the uniformly-OPEN chemo-refractory carcinomas -- the method
grades the gradient rather than flattening it.

Verified anchors (confirmed via PubMed):
* Matus 1986, J Am Vet Med Assoc, PMID 3721983 -- myeloma melphalan/
  cyclophosphamide/prednisone, median survival 540 d, response prognostic.
* Liptak 2004, J Am Vet Med Assoc, PMID 15521445 -- massive HCC liver lobectomy,
  MST >1460 d, NO local recurrence, 4.8% metastatic rate (vs 270 d non-surgical).
* Cancedda 2015, Vet Radiol Ultrasound, PMID 25703137 -- nasal carcinoma RT is
  standard of care but local recurrence is high; COX-2 in 71-95%; firocoxib
  improved quality of life, not PFS/OS.

Latest-research check (2022-2026, PubMed-verified):
* Insulinoma: toceranib phosphate in a 30-dog retrospective multicentre study gave
  median progression-free interval 561 d and median overall survival 656 d, with
  66.7% complete response / partial response / stable disease (Sheppard-Olivares
  et al. 2022, Vet Rec Open, PMID 35079406). This UPGRADES the insulinoma driver/RTK
  route (L2) and the metastatic-reservoir route (L6) to MEASURED PARTIAL: a systemic
  agent now measurably controls metastatic insulinoma for an interval -- but it is
  retrospective, not curative, and relapse is the rule, so it is NOT a closure.
  A second, independent controlled series corroborates benefit ABOVE the palliative
  standard (toceranib + palliative overall survival 399 d vs palliative alone 67 d,
  p=0.042; Alonso-Miguel et al. 2021, N Z Vet J, PMID 33944682) -- strengthening the
  PARTIAL (benefit now exceeds a defined standard, not just a no-treatment baseline)
  without closing it: both series are retrospective, neither an RCT, neither curative.
* Thyroid (medullary subtype): in a patient-derived organoid model, carboplatin,
  meloxicam and toceranib had NO effect on cell viability within achievable in-vivo
  concentrations (Scheemaeker et al. 2023, Vet Comp Oncol, PMID 36583463). This is a
  cautionary in-vitro note: the RTKI PARTIAL (L2) reflects consensus activity in the
  common differentiated subtypes; the medullary subtype is named as an open site.
* Nasal carcinoma: stereotactic body radiotherapy (SBRT) is in use, but the recent
  canine work is mechanistic (post-SBRT sinonasal immune dynamics, neutrophil/
  interferon shifts), not a durable-control outcome study (Ammons et al. 2026, Radiat
  Res, PMID 43164198). Two larger 2025 palliative-RT cohorts quantify the measured-
  but-non-durable local PARTIAL: a cyclical hypofractionated 'quad-shot' protocol in
  81 dogs gave clinical improvement in 77-90% with median PFI 207 d / OST 296 d
  (Cabral et al. 2025, Vet Comp Oncol, PMID 40851414), and a 41-dog comparison of two
  palliative protocols achieved ~100% clinical-sign control with MST 298-375 d (Hayes
  et al. 2025, Vet Radiol Ultrasound, PMID 41047698) -- high symptomatic response,
  finite survival, progression the rule. L8 stays PARTIAL with high post-RT recurrence unclosed.
  Combination re-examination of the immune route (L9): a single stage-IV nasal
  adenocarcinoma achieved radiographic complete response and 638-day survival on
  anti-PD-1 mAb + toceranib (Hu et al. 2026, Vet Med Sci, PMID 41772973) -- a
  promising immune/targeted combination, but one unconfirmed-by-cohort case, so L9
  stays OPEN pending a controlled series. The driver-target route (L2) also stays
  OPEN: the London 2012 multicentre toceranib cohort recorded clinical benefit in
  5/7 nasal-carcinoma dogs (PMID 22236194), but this is a single-arm,
  SD-predominant signal in n=7 within a mixed solid-tumour study with no comparison
  to the RT standard -- a candidate activity signal, below the closure bar.
* AGASACA: a dose-escalated radiotherapy protocol (10 x 4.0 Gy) gave MEASURED
  long-term locoregional control -- median overall survival 1534 d, local
  progression-free survival 1554 d, 1-year local-PFS 93.3% versus 821 d / 351 d /
  45.5% for a lower-dose protocol (Terauchi et al. 2026, J Small Anim Pract, PMID
  42754359). This upgrades the AGASACA local-control route (L8) to a MEASURED
  PARTIAL. The sublumbar-NODAL component of that route is now measurably addressable:
  stereotactic body RT to metastatic sacroiliac nodes in 25 dogs gave MST 451 d (best
  response CR 21% / PR 58% / SD 17%, only 12% treated-node progression) as an effective
  alternative to nodal extirpation (Martin et al. 2025, Vet Comp Oncol, PMID 40110661) --
  but non-durably (32% primary recurrence, ~48% late hind-limb gait toxicity), so nodal
  disease moves from uncontrolled to measured-but-non-durable and distant metastasis
  stays open. Toceranib has
  documented activity in anal-sac adenocarcinoma (and neuroendocrine tumours/GIST)
  in a systematic review (Frezoulis & Harper 2022, Vet Comp Oncol, PMID 34981886),
  so the driver/RTK route (L2) is a DERIVED PARTIAL (qualitative, no durable cure).
* CNS glioma: radiotherapy measurably controls canine glioma -- single-fraction
  stereotactic radiosurgery shrank tumour volume ~75% at 3 months with median
  survival 281-325 d versus 27 d unirradiated (p<.005; Eling et al. 2026, Cancers,
  PMID 43088234), and a 106-dog IMRT series showed glioma volume -83% at 6 months
  with lasting neurologic improvement (Ruessli et al. 2026, JVIM, PMID 42043980).
  This upgrades the CNS local-control route (L8) to a MEASURED PARTIAL -- but survival
  is <1 year and progressive disease returns, so it SLOWS, it does not close, and the
  behind-the-blood-brain-barrier sanctuary (L6) stays OPEN.
  Creative re-examination of the glioma immune route (L9): a systemic mRNA lipid-
  particle-aggregate vaccine reached and activated immunity WITHIN the brain tumour
  microenvironment in 10 dogs with histologically confirmed glioma (a genuine
  solution to the CNS-access + immunosuppression barrier), with median survival
  123-155 d and robust cytokine responses in responders (Carrera-Justiz et al. 2025,
  J Immunother Cancer, PMID 41218853). This is a real mechanistic breakthrough, but
  the survival comparison is only against historical PALLIATIVE care (not the RT
  standard) and the trial is single-arm (n=10); by the same bar that keeps OSA L9
  open (eVim beat only surgery-alone), glioma L9 stays OPEN -- documented as a
  measured creative candidate, not a standard-beating closure.
* CNS meningioma (distinct from glioma, and the commonest canine primary brain
  tumour): the local-control route is MUCH more durable than the glioma side of the
  same L8. A 110-dog definitive-intent 10x4 Gy radiotherapy protocol gave median
  time-to-progression 873 d, overall survival 756 d and disease-specific survival
  1078 d with only 10% transient toxicity (Ahrens et al. 2026, Vet Comp Oncol,
  PMID 42304866), and a 21-dog surgery +/- RT series gave MST 845 d with 28%
  recurrence and no statistically proven incremental RT benefit (Uno et al. 2026,
  JAAHA, PMID 42379561). This corrects the earlier claim that CNS survival is <1
  year -- true for glioma, false for meningioma -- so the meningioma L8 PARTIAL is a
  years-durable local control; recurrence (28%) and the glioma subtype keep it PARTIAL.
* Pulmonary carcinoma: a 39-dog cohort gives the first MEASURED survival gradient
  (Louie et al. 2026, Front Vet Sci, PMID 41960352) -- lobectomy alone had the longest
  median survival (568 d, best of four modalities), upgrading the L8 lobectomy PARTIAL
  from consensus to MEASURED. Two first-class findings on the systemic route: adjuvant
  maximum-tolerated-dose chemotherapy after surgery was WORSE than surgery alone
  (time-to-progression 143 vs 427 d, p=0.013; a NEGATIVE result), while in advanced/
  unresectable disease metronomic chemotherapy tripled the progression-free interval
  over MTD (168 vs 52 d) and beat no treatment -- a real but non-durable systemic
  benefit, so the metastatic/systemic route stays OPEN.
* Leukaemia: the indolent-CLL L4 PARTIAL is upgraded from consensus to MEASURED by a
  121-dog B-cell CLL cohort -- median survival 300 d overall, 423 d in non-Boxers, but
  an aggressive fraction (Boxers MST 178 d, Ki67>40% MST 173 d, high lymphocyte count or
  clinical signs) is not durably controlled (Rout et al. 2021, JVIM, PMID 33998726). The
  measurement both grounds the PARTIAL and names the open sub-sites; acute lymphoid/
  myeloid leukaemia stays OPEN (grave prognosis), and a small LGL T-cell CLL series
  (n=6) with immune-mediated cytopaenia is consistent but too small to close anything
  (Capasso et al. 2023, Animals, PMID 36766246).
* Oral SCC: electrochemotherapy gave MEASURED local control of lingual tumours
  (objective response 85.7%, complete response 71.4%, median OS 270 d), but dogs with
  tonsillar tumours died predominantly of pulmonary metastasis despite 80% local
  response (Vizcay et al. 2026, JAVMA, PMID 42785358); palliative transarterial
  embolisation reduced oral-tumour volume ~51% (Jeon et al. 2026, Vet Comp Oncol,
  PMID 41565473); and accelerated twice-daily fractionated RT in locally advanced
  GINGIVAL SCC gave a 93% response (7/14 CR) with median PFS 222 d / OS 322 d (Maeda
  et al. 2026, Am J Vet Res, PMID 41330080) -- corroborating local control across a
  second subsite and modality. L8 is a MEASURED PARTIAL for the rostral/lingual/
  gingival subset; tonsillar/caudal location and nodal/pulmonary metastasis stay OPEN.
  A controlled series in the DISTINCT entity of canine CUTANEOUS (sun-exposed) SCC --
  not the oral/tonsillar disease modelled here -- found surgery + ECT gave a 32% higher
  survival rate than surgery alone (HR 0.32, p=0.038; ECT +/- surgery objective response
  90.9%; de Castro Cunha et al. 2023, Vet Comp Oncol, PMID 36745052). This corroborates
  the ECT electroporation platform for SCC generally, but it is NOT transferred to the
  oral-SCC grade: cutaneous SCC is less aggressive, whereas the oral/tonsillar route
  dies of metastasis despite good local control, so the oral L8 PARTIAL and the
  metastatic OPEN are unchanged.
* Multiple myeloma: a refractory-MM case report found verdinexor gave the longest
  stable remission and bortezomib+dexamethasone controlled hyperglobulinaemia, while
  second-line proteasome inhibitors/TKIs were of limited efficacy (Jang et al. 2025,
  Animals, PMID 40867733). Case-level only -- it does not change the myeloma ledger
  (the melphalan/prednisolone PARTIAL stands); the relapsed/refractory site stays open.

Data-sparse cancers checked with NO route change (the honest negative of the sweep):
* Pulmonary carcinoma: the 2026 literature is surgical-technique (lung lobectomy with
  a linear stapler, 95% survival to discharge; Bonnemaison et al. 2026, N Z Vet J,
  PMID 43161189) and a prognostic CEA-biomarker study (Cabral et al. 2026, Vet Sci,
  PMID 43094019) -- it confirms the lobectomy local-control PARTIAL (L8) but adds no
  systemic/metastatic closure. The driver-target route (L2) gains NAMED candidate
  drivers (not a closure): RNA-seq of 36 canine pulmonary adenocarcinomas found
  recurrent SDC4::NRG1 fusions converging on HER2 (mutually exclusive with HER2
  alterations) and PTEN-axis disruptions, implicating HER2/TKI inhibition (Sakthikumar
  et al. 2026, Vet Comp Oncol, PMID 41914575) -- genomic target identification only,
  no canine in-vivo efficacy, so L2 stays OPEN.
* Pheochromocytoma: the surgical route (L8) is UPGRADED from consensus (DERIVED) to
  MEASURED on two independent cohorts -- adrenalectomy median survival 1169 d (3.2 y)
  in 53 dogs (Enright et al. 2022, Vet Surg, PMID 35141905) and tumour-related
  survival 3.96 y in a 302-dog multi-institutional series (Piegols et al. 2023, Vet
  Comp Oncol, PMID 37652746). Both find peri-operative phenoxybenzamine NOT associated
  with a survival or peri-operative-mortality benefit -- a first-class MEASURED
  negative that corrects the conventional alpha-blockade regimen named in the program.
  L8 stays PARTIAL (vena-caval invasion and distant metastasis remain unclosed); no
  canine MIBG radionuclide-therapy outcome data exists, so that creative route cannot
  be closed under the canine-reference invariant.
* Leukaemia, gastric/intestinal carcinoma and hepatocellular carcinoma: searches of
  the 2023-2026 window returned confirmatory surgical/chemotherapy series consistent
  with the existing consensus/measured grades, with no new bar-meeting mechanism that
  would upgrade or close an additional route. Their ledgers are unchanged; HCC retains
  its lobectomy local-recurrence CLOSURE. A 2026 deep-sweep addition for HCC names a
  genomics-guided multimodal candidate without changing any status: a single
  unresectable-HCC case combined the PARP inhibitor olaparib with cytoreductive surgery
  and canine IL-15, giving 10-month stability and a serum-AFP drop before recurring on
  cIL-15 withdrawal (died 20 mo; Dan et al. 2026, Front Vet Sci, PMID 42904074). This
  is encoded as a NAMED candidate at the driver (L2) and immune (L9) routes, explicitly
  n=1 and non-durable, so both stay OPEN.
"""

from __future__ import annotations

from collections.abc import Callable

from canine_onc.escape.construction_closure import promote_by_construction
from canine_onc.escape.efflux_irrelevance import (
    close_apoptosis_by_irrelevance,
    close_efflux_by_irrelevance,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["UNCOMMON_LEDGERS", "uncommon_ledger_factories"]

# The external-taxonomy axis skeleton: exactly one route per axis, so every
# universe built here is complete against the named taxonomy by construction.
_ENUM_SOURCE = "external-taxonomy:Hanahan-2022+Holohan-2013/Vasan-2019"
_AXES: tuple[tuple[str, str, str, str], ...] = (
    ("L1", "P-glycoprotein / ABCB1 drug efflux",
     "Efflux of any cytotoxic arm below the lethal intratumoural exposure.", "pharmacokinetic"),
    ("L2", "Driver-target escape",
     "Loss/bypass of the targeted driver, or absence of an actionable canine target.", "target"),
    ("L3", "Parallel survival-pathway bypass",
     "A redundant proliferation/survival pathway rescues the tumour.", "bypass"),
    ("L4", "Apoptosis resistance",
     "The tumour resists drug-induced apoptosis.", "apoptosis"),
    ("L5", "Drug-tolerant persister / dormancy",
     "A dormant/persister pool regrows after an initial response.", "phenotypic"),
    ("L6", "Distant metastatic reservoir",
     "Spread beyond the primary that local therapy cannot reach.", "sanctuary"),
    ("L7", "Clonal heterogeneity",
     "Pre-existing resistant subclones are selected.", "heterogeneity"),
    ("L8", "Local tumour bed / stromal microenvironment",
     "Residual disease and supporting stroma at the primary site drive recurrence.", "microenvironment"),
    ("L9", "Immune evasion",
     "The tumour evades host immune clearance.", "immune"),
    ("L10", "Metabolic dependency escape",
     "The tumour rewires metabolism to survive; none targeted.", "metabolic"),
)

# A per-cancer override of the default-OPEN closure for one axis tag.
# (status, closing_mechanism, evidence_claim_or_None, sites_open)
_Override = tuple[ClosureStatus, str, "Claim | None", tuple[str, ...]]


def _consensus(name: str, statement: str, source: str) -> Claim:
    """A qualitative, established-consensus closure claim (DERIVED, no invented number)."""
    return Claim(name, statement,
                 Provenance(Grade.DERIVED, source=source,
                            note="established veterinary-oncology consensus; qualitative, "
                                 "no fabricated measurement attached"))


def _measured(name: str, statement: str, source: str, note: str) -> Claim:
    """A closure grounded on a verified canine measurement (PMID)."""
    return Claim(name, statement, Provenance(Grade.MEASURED, source=source, note=note))


def _build(cancer: str, program: str, overrides: dict[str, _Override]) -> ClosureLedger:
    closures: list[RouteClosure] = []
    for tag, routename, mechanism, axis in _AXES:
        route = EscapeRoute(tag, routename, mechanism, axis, _ENUM_SOURCE)
        if tag in overrides:
            status, closing, claim, sites_open = overrides[tag]
            closures.append(RouteClosure(route, status, closing, claim, sites_open))
        else:
            closures.append(
                RouteClosure(route, ClosureStatus.OPEN,
                             "none (no closing mechanism meets the bar)", None))
    return ClosureLedger(cancer, program, tuple(closures))


# --------------------------------------------------------------------------- specs
# PMID-anchored sources
_MM = "PMID:3721983"       # Matus 1986 -- myeloma melphalan/pred, MST 540 d
_HCC = "PMID:15521445"     # Liptak 2004 -- massive HCC lobectomy, no local recurrence
_NASAL = "PMID:25703137"   # Cancedda 2015 -- nasal carcinoma RT (high recurrence), COX-2/firocoxib
_INS = "PMID:35079406"     # Sheppard-Olivares 2022 -- insulinoma toceranib, PFI 561 d, OS 656 d (n=30)
_INS2 = "PMID:33944682"    # Alonso-Miguel 2021 -- controlled: toceranib+palliative 399 d vs palliative 67 d (p=0.042)
_MTCORG = "PMID:36583463"  # Scheemaeker 2023 -- medullary thyroid organoid: no toceranib effect in vitro
_AGRT = "PMID:42754359"    # Terauchi 2026 -- AGASACA dose-escalated RT, MST 1534 d, local-PFS 1554 d
_TOCREV = "PMID:34981886"  # Frezoulis 2022 -- toceranib systematic review (AGASACA/NET/GIST activity)
_AGTOC = "PMID:40234196"   # Morey 2025 -- toceranib durable HHM control in 2 metastatic AGASACA (12-15 mo)
_AGPDGFRB = "PMID:41472102"  # Dell'Aere 2025 -- PDGFRb expressed in 43/51 AGASACA + 27/33 nodal mets
_AGSBRT = "PMID:40110661"  # Martin 2025 -- SBRT to metastatic sublumbar nodes in 25 AGASACA, MST 451 d, CR 21%/PR 58%
_AGTOC2 = "PMID:22236194"  # London 2012 -- toceranib solid tumours; AGASACA clinical benefit 28/32 (8 PR, 20 SD)
_GLIORT = "PMID:43088234"  # Eling 2026 -- canine glioma SRS, MST 281-325 d vs 27 d untreated (p<.005)
_GLIORT2 = "PMID:42043980" # Ruessli 2026 -- 106-dog IMRT, glioma -83% at 6 mo, lasting neuro improvement
_OSCCECT = "PMID:42785358" # Vizcay 2026 -- oral SCC electrochemotherapy, lingual ORR 85.7%, MOS 270 d
_OSCCRT = "PMID:41330080"  # Maeda 2026 -- accelerated fx RT gingival SCC, 93% response, PFS 222 d/OS 322 d
_I131 = "PMID:40467525"    # Chamseddine 2025 -- I-131 in 32 dogs with thyroid carcinoma; SAA OR 10.28 (p=.02)
_THYTOC = "PMID:22236194"  # London 2012 -- toceranib solid tumours; thyroid CB 12/15 (4 PR, 8 SD)
_PHEOTOC = "PMID:39973216" # Chalfon 2025 -- toceranib, 10 inoperable PCC: 80% clinical benefit, mPFS 112 d
_PHEOSURG = "PMID:35141905"  # Enright 2022, Vet Surg -- 53 dogs, adrenalectomy MST 1169 d (3.2 y)
_PHEOSURG2 = "PMID:37652746" # Piegols 2023, Vet Comp Oncol -- 302-dog multi-inst, survival 3.96 y; phenoxybenzamine no benefit
_OLAP = "PMID:40616061"    # Pasaol 2025 -- olaparib (PARP) single-agent + DOX-sensitiser in canine leukaemia/lymphoma lines (in-vitro)
_VEN = "PMID:36433867"     # Jegatheeson 2023 -- BH3 mimetics (venetoclax/navitoclax) in primary canine haem cancers (in-vitro): T-cell sensitive, non-indolent B-cell resistant
_MMSALV = "PMID:40867733"  # Jang 2025 -- refractory canine MM: verdinexor longest remission, bortezomib+dex active (N=1, non-durable)
_HCCSBRT = "PMID:42002308" # Newberry 2026 -- SBRT in 12 HCC dogs, MST 301 d but grade 4-5 hepatotoxicity
_HCCTKI = "PMID:38840628"  # Lee 2024 -- canine HCC lines toceranib>sorafenib sensitivity (in-vitro/xenograft)
_HCCMULTI = "PMID:42904074" # Dan 2026, Front Vet Sci -- n=1 canine HCC: genomics-guided olaparib (PARP) + cytoreductive surgery + canine IL-15; 10-mo stability, AFP drop, rebound on cIL-15 withdrawal, died 20 mo
_MENRT = "PMID:42304866"   # Ahrens 2026 -- Zurich 10x4 Gy meningioma RT, 110 dogs, TTP 873 d, OS 756 d, DSS 1078 d
_MENSURG = "PMID:42379561" # Uno 2026 -- meningioma surgery +/- RT, 21 dogs, MST 845 d, 28% recurrence, no proven RT benefit
_PPCCHEMO = "PMID:41960352" # Louie 2026 -- 39-dog PPC: surgery MST 568 d; adjuvant MTD worse; metronomic PFI 3x MTD
_PPCFUS = "PMID:41914575"  # Sakthikumar 2026, Vet Comp Oncol -- RNA-seq of 36 canine pulmonary adenocarcinomas: recurrent SDC4::NRG1 fusions (converge on HER2), PTEN-axis disruptions -- candidate targetable drivers, genomic only (no in-vivo efficacy)
_BCLL = "PMID:33998726"    # Rout 2021 -- 121-dog B-cell CLL, MST 300 d (non-Boxer 423, Boxer 178, Ki67>40% 173)
_CANCART = "PMID:41376156" # Goodman 2026, Mol Ther -- first-in-canine anti-CD20 CAR-T (canine 4-1BB-CD3z) induced CD20-neg outgrowth, did NOT persist/deplete B cells; human-BBz superior via FcER-gamma-I/Syk-NF-kB (xenograft/mechanistic)
# Ammons 2026 (PMID 43164198) -- nasal SBRT immune dynamics (mechanistic, not an outcome study)


def _multiple_myeloma() -> ClosureLedger:
    return _build(
        "canine multiple myeloma / plasma cell tumour",
        "melphalan + prednisolone (+/- cyclophosphamide)",
        {
            "L4": (ClosureStatus.PARTIAL,
                   "alkylator-induced apoptosis (melphalan/cyclophosphamide + prednisolone)",
                   _measured("mm-alkylator",
                             "Alkylator + prednisolone is genuinely active in canine multiple myeloma "
                             "(median survival 540 d; response significantly related to prognosis), but "
                             "relapse is the rule and hypercalcaemia / Bence-Jones proteinuria shorten "
                             "survival. For the relapsed/refractory fraction the creative salvage agents "
                             "are documented only at case level and are non-durable: verdinexor (XPO1) "
                             "gave the longest stable remission and bortezomib+dexamethasone controlled "
                             f"hyperglobulinaemia, but toxicity limited use and the dog died of "
                             f"hyperviscosity (PMID {_MMSALV.split(':')[1]}); 2nd-line proteasome "
                             "inhibitors and TKIs showed limited efficacy.",
                             _MM, "measured MST and prognostic response; not curative; refractory salvage "
                                  "is case-level and non-durable"),
                   ("relapsed/refractory-disease", "hypercalcaemic/high-burden-cases")),
        },
    )


def _leukemia() -> ClosureLedger:
    return _build(
        "canine leukaemia (lymphoid and myeloid)",
        "chlorambucil + prednisolone (indolent CLL); cytotoxic induction (acute, grave)",
        {
            "L4": (ClosureStatus.PARTIAL,
                   "chlorambucil control of indolent B-cell CLL (measured, heterogeneous course)",
                   _measured("leuk-indolent",
                             "Indolent B-cell chronic lymphocytic leukaemia is controlled with chlorambucil/"
                             "prednisolone but with a MEASURED, heterogeneous course: in 121 dogs the median "
                             "survival was 300 d overall (non-Boxer 423 d), and an aggressive fraction is NOT "
                             "durably controlled -- Boxers (MST 178 d), high proliferation (Ki67>40%, MST 173 d) "
                             f"and high lymphocyte count / clinical signs all shortened survival (PMID "
                             f"{_BCLL.split(':')[1]}). Acute leukaemias respond poorly and carry a grave "
                             "prognosis. A creative apoptosis/DNA-repair fix for the grave acute/resistant "
                             "fraction -- the PARP inhibitor olaparib -- showed single-agent activity and "
                             "doxorubicin chemosensitisation in canine leukaemia lines (CLB70, GL-1) with "
                             f"DDR-mutation-dependent sensitivity (PMID {_OLAP.split(':')[1]}), but this is "
                             "in-vitro only and does not close the route. The canonical human-CLL apoptosis "
                             "fix -- BCL-2 inhibition with the BH3 mimetic venetoclax -- was tested on primary "
                             "canine haematological-cancer cells and, importantly, does NOT address the open "
                             "aggressive fraction even in vitro: neoplastic T lymphocytes were venetoclax-"
                             "sensitive (EC50 ~0.023 uM) but most non-indolent B-cell cancers were resistant "
                             "(EC50 ~288 uM), and BCL2 protein level did not predict sensitivity (PMID "
                             f"{_VEN.split(':')[1]}) -- in-vitro, uncontrolled, and a mechanistic negative for "
                             "the aggressive-BCLL site rather than a fix. The mitochondrial-priming model "
                             "(canine_onc.escape.apoptotic_priming) formalises why: the ~4-log B-vs-T EC50 "
                             "gap puts the B-cell anti-apoptotic buffer above any tolerable single-agent "
                             "exposure, so closing the route needs a second guardian (BCL-xL/MCL1), not dose.",
                             _BCLL, "measured 121-dog BCLL MST 300 d; aggressive Boxer/high-Ki67/high-count "
                                    "fraction and acute leukaemias remain open"),
                   ("aggressive-BCLL-(Boxer/high-Ki67/high-count)", "acute-lymphoid/myeloid-leukaemia",
                    "Richter-type-transformation")),
            # Immune route (L9): the rational cellular effector (CD20 CAR-T) is actively
            # developed in dogs but does not yet clear the disease -- a MEASURED negative.
            "L9": (ClosureStatus.OPEN,
                   ("none meets the bar. The rational cellular effector -- anti-CD20 CAR-T -- has a "
                    "first-in-canine result that is explicitly a negative: canine 4-1BB-CD3zeta CAR-T "
                    "induced CD20-negative lymphoma/leukaemia outgrowth and did NOT persist or deplete "
                    "B cells; a human-4-1BB-CD3zeta design was superior via an FcER-gamma-I/Syk-NF-kB "
                    f"innate-like axis in a canine B-cell leukaemia xenograft (PMID {_CANCART.split(':')[1]}). "
                    "Mechanistic/xenograft progress on the known persistence gap, not a durable canine "
                    "response, so L9 stays OPEN"),
                   None, ()),
        },
    )


def _agasaca() -> ClosureLedger:
    return _build(
        "canine apocrine gland anal sac adenocarcinoma (AGASACA)",
        "surgical excision + dose-escalated radiotherapy +/- toceranib; hypercalcaemia management",
        {
            "L8": (ClosureStatus.PARTIAL,
                   "surgery + dose-escalated radiotherapy (10 x 4.0 Gy) long-term locoregional control",
                   _measured("agasaca-local",
                             "A dose-escalated RT protocol (10 x 4.0 Gy) gave median overall survival "
                             "1534 d, local progression-free survival 1554 d and 1-year local-PFS 93.3% in "
                             "canine AGASACA (vs 821/351 d and 45.5% for a lower-dose protocol). The "
                             "sublumbar-NODAL route is now measurably addressable too: stereotactic body RT "
                             "to metastatic sacroiliac nodes in 25 dogs gave MST 451 d, best response complete "
                             "21% / partial 58% / stable 17%, with only 12% treated-node progression -- an "
                             f"effective alternative to nodal extirpation (PMID {_AGSBRT.split(':')[1]}) -- but "
                             "it is non-durable (32% primary-mass recurrence, late hind-limb gait toxicity in "
                             "~48%), and DISTANT metastasis stays uncontrolled.",
                             _AGRT + "+" + _AGSBRT,
                             "measured locoregional + nodal control; nodal non-durable, distant metastasis open"),
                   ("sublumbar-nodal-metastasis-(SBRT-controls-but-non-durable)", "distant-metastasis")),
            "L2": (ClosureStatus.PARTIAL,
                   ("toceranib phosphate (multi-RTK inhibition) gives MEASURED clinical benefit in AGASACA, "
                    "with PDGFRb target expression and case-level durable paraneoplastic control"),
                   _measured("agasaca-toceranib",
                             "Toceranib gave MEASURED clinical benefit in 28/32 dogs with AGASACA (8 partial "
                             "responses, 20 stable disease) in a multicentre solid-tumour cohort (PMID "
                             + _AGTOC2.split(':')[1] + "); a systematic review concurs it may have efficacy "
                             "in anal-sac adenocarcinoma. Primary data corroborate the target and the "
                             "effect: PDGFRb is expressed in 43/51 AGASACA and 27/33 nodal metastases (PMID "
                             + _AGPDGFRB.split(':')[1] + "), and toceranib monotherapy gave durable control "
                             "of malignant hypercalcaemia (12-15 mo) with stable gross disease in 2 dogs "
                             "with metastatic AGASACA (PMID " + _AGTOC.split(':')[1] + ") -- a real but "
                             "partial, non-curative RTK effect (mostly stable disease, not remission) that "
                             "does not close metastasis.",
                             _AGTOC2 + "+" + _AGPDGFRB + "+" + _AGTOC,
                             "multicentre cohort (AGASACA clinical benefit 28/32; 8 PR, 20 SD); "
                             "predominantly stable disease, non-curative; metastasis not closed"),
                   ("no-durable-response-established", "metastatic-disease")),
        },
    )


def _insulinoma() -> ClosureLedger:
    return _build(
        "canine insulinoma (pancreatic beta-cell tumour)",
        "partial pancreatectomy + toceranib + medical glycaemic control (diazoxide/prednisolone)",
        {
            "L8": (ClosureStatus.PARTIAL,
                   "partial pancreatectomy removes the primary, prolonging the euglycaemic interval",
                   _consensus("insulinoma-surgery",
                              "Partial pancreatectomy removes the primary and prolongs normoglycaemia "
                              "(consensus); nodal/hepatic metastasis is frequently present at diagnosis and "
                              "is not closed, and medical therapy controls hypoglycaemia symptomatically "
                              "rather than killing tumour.",
                              "consensus:ACVIM-insulinoma"),
                   ("nodal/hepatic-metastasis-at-diagnosis", "post-surgical-recurrent-hypoglycaemia")),
            # 2022 upgrade: toceranib is a MEASURED systemic signal (retrospective, not curative).
            "L2": (ClosureStatus.PARTIAL,
                   "toceranib phosphate (multi-RTK inhibition) measurably controls insulinoma",
                   _measured("insulinoma-toceranib",
                             "Toceranib gave median progression-free interval 561 d and overall survival "
                             "656 d with 66.7% complete/partial response or stable disease in 30 dogs with "
                             "insulinoma (" + _INS.split(':')[1] + "). A second, independent controlled series "
                             "corroborates benefit ABOVE the palliative standard: toceranib + palliative care "
                             "gave overall survival 399 d versus 67 d for palliative care alone (diet/prednisone/"
                             "+/-octreotide), p=0.042 (" + _INS2.split(':')[1] + ") -- a measured systemic "
                             "benefit over the applicable standard, but both series are retrospective and "
                             "neither is curative (relapse the rule).",
                             _INS + "+" + _INS2,
                             "two independent cohorts (n=30; controlled n=5 vs 7); measured benefit over "
                             "palliative standard; still retrospective, not an RCT; not curative"),
                   ("relapsed/progressive-disease", "no-prospective-RCT-confirmation")),
            "L6": (ClosureStatus.PARTIAL,
                   "toceranib delays progression of metastatic insulinoma (does not clear it)",
                   _measured("insulinoma-toceranib-met",
                             "In the same 30-dog series toceranib measurably prolonged the progression-free "
                             "interval (561 d) of a disease with a high metastatic rate, controlling -- not "
                             "eradicating -- the metastatic reservoir.",
                             _INS, "measured interval control of metastatic disease; not eradication"),
                   ("eventual-metastatic-progression", "hepatic/nodal-bulk-disease")),
        },
    )


def _thyroid_carcinoma() -> ClosureLedger:
    return _build(
        "canine thyroid carcinoma",
        "thyroidectomy +/- radiotherapy; toceranib/masitinib",
        {
            "L8": (ClosureStatus.PARTIAL,
                   "surgery +/- radiotherapy local control of mobile tumours",
                   _consensus("thyroid-local",
                              "Freely-mobile canine thyroid carcinomas are well controlled by surgery "
                              "+/- radiotherapy (consensus); fixed/invasive tumours and pulmonary "
                              "metastasis are not.",
                              "consensus:ACVIM-thyroid"),
                   ("fixed/invasive-tumours", "pulmonary-metastasis")),
            # Creative modality for the metastatic route: targeted-radionuclide I-131, which
            # iodine-avid thyroid carcinoma concentrates, delivering beta radiation to distant
            # iodine-avid metastases -- a MEASURED but partial, iodine-avidity-dependent effect.
            "L6": (ClosureStatus.PARTIAL,
                   ("radioiodine (I-131) targets iodine-avid tumour including distant metastases; "
                    "higher administered activity improves response (OR 10.28)"),
                   _measured("thyroid-i131",
                             "In 32 dogs with thyroid carcinoma treated with I-131, higher specific "
                             "administered activity significantly improved the odds of response "
                             "(OR 10.28, p=0.02) and tumour radiation-dose uptake affected survival, "
                             "while metastasis stage still worsened it (p<0.01) -- a real but partial, "
                             "iodine-avidity- and dose-dependent effect on metastatic disease.",
                             _I131, "retrospective 32-dog cohort; only iodine-avid/differentiated "
                                    "tumours concentrate I-131; not curative in metastatic disease"),
                   ("non-iodine-avid/poorly-differentiated-tumours", "bulky-metastatic-burden",
                    "durable-metastatic-control-not-shown")),
            "L2": (ClosureStatus.PARTIAL,
                   "receptor-tyrosine-kinase inhibition (toceranib) gives MEASURED clinical benefit",
                   _measured("thyroid-rtki",
                             "Toceranib gave MEASURED clinical benefit in 12/15 dogs with thyroid carcinoma "
                             "(4 partial responses, 8 stable disease) in a multicentre solid-tumour cohort "
                             "(PMID " + _THYTOC.split(':')[1] + "); the reported objective response rate is "
                             "~25% with stable disease in a further 50-60% (PMID 22630170), and a phase I "
                             "carboplatin+toceranib study saw responses across mixed histologies including "
                             "thyroid (PMID 28799187). But no DURABLE response is established, and in a "
                             "patient-derived MEDULLARY thyroid organoid model toceranib had no effect on "
                             "viability at achievable concentrations (PMID 36583463), so the medullary "
                             "subtype is an explicit open site.",
                             _THYTOC + "+" + _MTCORG,
                             "multicentre cohort (thyroid clinical benefit 12/15; 4 PR, 8 SD); differentiated "
                             "subtype only; non-durable; medullary subtype shows in-vitro non-response"),
                   ("no-durable-canine-response-established", "medullary-subtype-in-vitro-non-response")),
        },
    )


def _nasal_carcinoma() -> ClosureLedger:
    return _build(
        "canine nasal carcinoma",
        "definitive-intent radiotherapy (+/- firocoxib)",
        {
            "L8": (ClosureStatus.PARTIAL,
                   "radiotherapy local control (COX-2 inhibition adds quality of life, not survival)",
                   _measured("nasal-rt",
                             "Radiotherapy is the standard of care for canine nasal carcinoma but local "
                             "recurrence after treatment is high; COX-2 is expressed in 71-95% and adding "
                             "firocoxib improved quality of life without a significant PFS/OS gain.",
                             _NASAL, "RT standard of care with high measured local recurrence; "
                                     "COX-2 inhibition QoL-only"),
                   ("high-post-radiotherapy-local-recurrence", "nodal-involvement",
                    "SBRT-studied-mechanistically-only-no-durable-control-gain-PMID-43164198")),
        },
    )


def _pulmonary_carcinoma() -> ClosureLedger:
    return _build(
        "canine primary pulmonary carcinoma",
        "lung lobectomy (solitary primary)",
        {
            "L8": (ClosureStatus.PARTIAL,
                   "lobectomy of a solitary primary (measured longest survival)",
                   _measured("pulm-lobectomy",
                             "Lobectomy of a solitary canine pulmonary carcinoma gives the longest MEASURED "
                             "survival -- median 568 d, significantly better than every other modality in a "
                             f"39-dog cohort (PMID {_PPCCHEMO.split(':')[1]}); nodal involvement and multifocal/"
                             "metastatic disease markedly worsen outcome and are not closed. Systemic control is "
                             "weak: adjuvant maximum-tolerated-dose chemotherapy after surgery was WORSE than "
                             "surgery alone (time-to-progression 143 vs 427 d, p=0.013), and for advanced/"
                             "unresectable disease chemotherapy only delayed progression (metronomic PFI 168 d "
                             "vs MTD 52 d; stable disease 57%, partial response 29%) -- better than no treatment "
                             "but non-durable, so the metastatic/systemic route stays open.",
                             _PPCCHEMO, "measured: surgery MST 568 d (best); adjuvant MTD harmful; "
                                        "metronomic modest + non-durable"),
                   ("nodal-involvement", "multifocal/metastatic-disease")),
            # Driver-target route (L2): a 2026 genomic landscape now NAMES candidate canine
            # drivers, upgrading L2 from "no actionable target known" to "named candidates,
            # untested in vivo" -- still OPEN (target identification is not a therapy).
            "L2": (ClosureStatus.OPEN,
                   ("none meets the bar, but candidate targetable drivers are now NAMED: RNA-seq of 36 "
                    "canine pulmonary adenocarcinomas found recurrent SDC4::NRG1 fusions (mutually "
                    "exclusive with HER2 alterations and converging on HER2 signalling) and PTEN-axis "
                    f"disruptions (PMID {_PPCFUS.split(':')[1]}), implicating HER2/tyrosine-kinase "
                    "inhibition as a rational targeted approach. This is genomic target identification "
                    "only -- no canine in-vivo efficacy or durability -- so L2 stays OPEN"),
                   None, ()),
        },
    )


def _hepatocellular_carcinoma() -> ClosureLedger:
    return _build(
        "canine hepatocellular carcinoma (massive form)",
        "curative-intent liver lobectomy",
        {
            # Discriminator: lobectomy CLOSES local recurrence on MEASURED data.
            "L8": (ClosureStatus.CLOSED,
                   "curative-intent liver lobectomy (no local recurrence after resection)",
                   _measured("hcc-lobectomy",
                             "Curative-intent liver lobectomy for massive canine hepatocellular carcinoma "
                             "achieved NO local recurrence with a median survival >1460 d, versus 270 d "
                             "without surgery -- the local tumour-bed route is closed for the resectable "
                             "massive form.",
                             _HCC, "measured: 0% local recurrence, MST >1460 d (surgical vs 270 d)"),
                   ()),
            "L6": (ClosureStatus.PARTIAL,
                   "resection with a low measured metastatic rate",
                   _measured("hcc-metastasis",
                             "The massive form has a low metastatic rate (~4.8%) and only ~9.5% died of "
                             "disease after resection; the small metastatic minority and the nodular/"
                             "diffuse forms are not closed. The non-resectable forms have been probed "
                             "without closure: stereotactic body RT in 12 dogs gave MST 301 d -- barely "
                             "above the ~270 d no-surgery baseline -- with serious hepatotoxicity "
                             f"(grade 4-5 incl. liver failure) (PMID {_HCCSBRT.split(':')[1]}), and "
                             "toceranib is only in-vitro-active on canine HCC lines (more than sorafenib) "
                             f"(PMID {_HCCTKI.split(':')[1]}).",
                             _HCC, "measured 4.8% metastatic rate; minority/other-forms remain open; "
                                   "SBRT marginal+toxic, TKI in-vitro only"),
                   ("the-~5%-metastatic-cases", "nodular/diffuse-(non-massive)-forms")),
            # Driver-target route (L2): a named, genomics-guided candidate, single-case only.
            "L2": (ClosureStatus.OPEN,
                   ("none meets the bar. Molecular-targeted options for unresectable canine HCC are "
                    "case-level and in-vitro: a genomics-guided multimodal case gave the PARP inhibitor "
                    "olaparib with cytoreductive surgery and canine IL-15, reaching 10-month clinical/"
                    "radiographic stability with a serum-AFP drop, but the tumour recurred when cIL-15 was "
                    f"stopped and olaparib reduced, and the dog died at 20 months (n=1, PMID {_HCCMULTI.split(':')[1]}); "
                    f"toceranib is only in-vitro-active on canine HCC lines (PMID {_HCCTKI.split(':')[1]}). "
                    "A named, DDR-/genomics-guided candidate combination, not a canine-corroborated closure"),
                   None, ()),
            # Immune route (L9): the cIL-15 arm of that same single case -- a named effector, n=1.
            "L9": (ClosureStatus.OPEN,
                   ("none meets the bar. Canine IL-15 immunotherapy was used as the micrometastasis-control "
                    "arm of the olaparib multimodal HCC case and its withdrawal coincided with AFP rebound "
                    f"and recurrence (n=1, PMID {_HCCMULTI.split(':')[1]}) -- a named immune effector direction, "
                    "single-case and not durable, so L9 stays OPEN"),
                   None, ()),
        },
    )


def _gastric_intestinal_carcinoma() -> ClosureLedger:
    return _build(
        "canine gastric / intestinal carcinoma",
        "surgical resection (+/- adjuvant chemotherapy)",
        {
            "L8": (ClosureStatus.PARTIAL,
                   "surgical resection local control (intestinal more favourable than gastric)",
                   _consensus("gi-resection",
                              "Surgical resection gives local control of canine intestinal carcinoma with a "
                              "more favourable outcome than gastric carcinoma (consensus); carcinomatosis "
                              "and nodal/distant metastasis are not closed. For non-resectable rectal "
                              "carcinoma a palliative probe exists but does not close the route: piroxicam "
                              "suppositories gave owner-reported clinical benefit in 4/8 dogs (2 complete, "
                              "mostly stable disease) with renal toxicity, an uncontrolled case series only "
                              "(PMID 41408490).",
                              "consensus:ACVIM-GI-carcinoma"),
                   ("gastric-location", "carcinomatosis/metastasis")),
        },
    )


def _pheochromocytoma() -> ClosureLedger:
    return _build(
        "canine pheochromocytoma (adrenal medulla)",
        "adrenalectomy + peri-operative phenoxybenzamine",
        {
            "L8": (ClosureStatus.PARTIAL,
                   "adrenalectomy gives measured multi-year survival for non-invasive pheochromocytoma",
                   _measured("pheo-adrenalectomy",
                             "Adrenalectomy for canine pheochromocytoma gives MEASURED long-term survival in "
                             "two independent cohorts: median 1169 d (3.2 y) in 53 dogs surviving to discharge, "
                             "with recurrence/metastasis in only 3/8 ("
                             + _PHEOSURG.split(':')[1] + "), and tumour-related survival 3.96 y with 87% "
                             "discharge in a 302-dog multi-institutional series ("
                             + _PHEOSURG2.split(':')[1] + "). Both series find peri-operative phenoxybenzamine "
                             "NOT associated with a survival or peri-operative-mortality benefit -- a measured "
                             "negative correcting the conventional alpha-blockade regimen. Vena-caval invasion "
                             "and distant metastasis remain unclosed and raise operative risk.",
                             _PHEOSURG + "+" + _PHEOSURG2,
                             "two independent cohorts (n=53; n=302 multi-institutional); measured 3.2-3.96 y "
                             "survival; phenoxybenzamine benefit not supported; invasive/metastatic minority open"),
                   ("vena-caval-invasion", "metastasis", "phenoxybenzamine-benefit-unsupported")),
            # Creative systemic option for the inoperable/metastatic driver route (L2):
            # toceranib (VEGFR/PDGFR/KIT RTK inhibition) in the macroscopic setting.
            "L2": (ClosureStatus.OPEN,
                   ("none meeting the bar (measured engagement, no site where it is met) -- receptor-tyrosine-kinase inhibition (toceranib) gives clinical benefit in 80% of "
                    "dogs with inoperable/macroscopic pheochromocytoma, but control is short (median "
                    "progression-free survival ~112 d)"),
                   _measured("pheo-toceranib",
                             "In 10 dogs with high-risk (inoperable/macroscopic) pheochromocytoma, "
                             "toceranib produced clinical benefit in 80% (4 stable disease, median TTP "
                             "176.5 d; 2 partial responses) with a median progression-free survival of "
                             "112 d -- a real but partial, non-durable RTK-inhibition effect.",
                             _PHEOTOC, "retrospective 16-dog adrenal-tumour cohort (10 PCC); "
                                       "well-tolerated; short progression-free survival, not curative"),
                   ("durable-control-not-shown", "distant-metastasis")),
        },
    )


def _cns_glioma_meningioma() -> ClosureLedger:
    led = _build(
        "canine CNS tumours (glioma and meningioma)",
        "surgical resection +/- radiotherapy (meningioma); radiotherapy (glioma)",
        {
            "L8": (ClosureStatus.PARTIAL,
                   "surgery +/- radiotherapy durably controls meningioma; RT measurably shrinks glioma",
                   _measured("cns-rt",
                             "Meningioma (the commonest canine primary brain tumour) is durably controlled: a "
                             "110-dog definitive-intent 10x4 Gy protocol gave median time-to-progression 873 d, "
                             "overall survival 756 d and disease-specific survival 1078 d with only 10% transient "
                             f"toxicity (PMID {_MENRT.split(':')[1]}), and a 21-dog surgery +/- RT series gave MST "
                             f"845 d (PMID {_MENSURG.split(':')[1]}) -- so the meningioma local route is years-durable, "
                             "not <1 year. Glioma responds too -- single-fraction stereotactic radiosurgery shrank "
                             "tumour ~75% at 3 mo with median survival 281-325 d vs 27 d unirradiated (p<.005), and a "
                             "106-dog IMRT series showed glioma volume -83% at 6 mo with lasting neurologic "
                             "improvement -- but glioma survival stays <1 year and recurs. RT durably controls "
                             "meningioma locally yet closes neither glioma progression nor recurrence overall.",
                             _MENRT + "+" + _MENSURG + "+" + _GLIORT + "+" + _GLIORT2,
                             "measured years-durable meningioma control; glioma non-durable, recurrence returns"),
                   ("glioma-progressive-disease-by-6-9-months", "post-treatment-recurrence")),
            # the CNS/BBB is itself the sanctuary -- state it explicitly rather than leave it generic
            "L6": (ClosureStatus.OPEN,
                   "none (the CNS behind the blood-brain barrier is itself an unaddressed sanctuary)",
                   None, ()),
        },
    )
    return led


def _oral_scc() -> ClosureLedger:
    return _build(
        "canine oral squamous cell carcinoma",
        "wide surgical excision +/- radiotherapy (+/- piroxicam)",
        {
            "L8": (ClosureStatus.PARTIAL,
                   "wide excision / radiotherapy / electrochemotherapy local control (rostral/lingual)",
                   _measured("oscc-local",
                             "Rostral/mandibular canine oral SCC is controlled by wide excision +/- "
                             "radiotherapy (consensus); electrochemotherapy gave MEASURED local control "
                             "of lingual tumours (ORR 85.7%, CR 71.4%, median OS 270 d); and accelerated "
                             "fractionated RT gave a 93% response in gingival SCC (median OS 322 d, "
                             f"PMID {_OSCCRT.split(':')[1]}); but tonsillar/caudal SCC die predominantly of "
                             "pulmonary metastasis despite high local response.",
                             _OSCCECT, "measured local control of rostral/lingual/gingival subset; "
                                       "tonsillar/caudal and metastatic routes remain open"),
                   ("tonsillar/caudal-location", "nodal/pulmonary-metastasis")),
        },
    )


# Raw (pre-construction) factories, one per uncommon-tier cancer.
_RAW_UNCOMMON: dict[str, Callable[[], ClosureLedger]] = {
    "multiple_myeloma": _multiple_myeloma,
    "leukemia": _leukemia,
    "agasaca": _agasaca,
    "insulinoma": _insulinoma,
    "thyroid_carcinoma": _thyroid_carcinoma,
    "nasal_carcinoma": _nasal_carcinoma,
    "pulmonary_carcinoma": _pulmonary_carcinoma,
    "hepatocellular_carcinoma": _hepatocellular_carcinoma,
    "gastric_intestinal_carcinoma": _gastric_intestinal_carcinoma,
    "pheochromocytoma": _pheochromocytoma,
    "cns_tumour": _cns_glioma_meningioma,
    "oral_scc": _oral_scc,
}


def _with_construction(key: str, factory: Callable[[], ClosureLedger]) -> Callable[[], ClosureLedger]:
    """Wrap a raw factory so its allow-listed drug-resistance routes (L1/L3/L7) are
    promoted OPEN -> PARTIAL by the orthogonal-effector construction argument.

    Diseases with no non-pharmacologic local modality (leukaemia, multiple myeloma)
    are absent from the allow-list, so ``promote_by_construction`` returns them
    unchanged -- they stay OPEN.
    """
    return lambda: close_apoptosis_by_irrelevance(
        key, close_efflux_by_irrelevance(key, promote_by_construction(key, factory()))
    )


# Public map: each ledger carries its construction PARTIALs (single verdict,
# whether reached via this map or via the registry).
UNCOMMON_LEDGERS: dict[str, Callable[[], ClosureLedger]] = {
    key: _with_construction(key, factory) for key, factory in _RAW_UNCOMMON.items()
}


def uncommon_ledger_factories() -> dict[str, Callable[[], ClosureLedger]]:
    """The uncommon-tier cancer-key -> ledger-factory map (for the registry)."""
    return dict(UNCOMMON_LEDGERS)
