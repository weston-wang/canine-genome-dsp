"""Canine primary pulmonary carcinoma: a hand-built escape universe.

Report 474. Replaces report 472's shared ten-axis template for this disease.

**Eleven routes on eleven axes**, the eleventh being the ``paraneoplastic`` axis introduced
for multiple myeloma in report 473: canine lung adenocarcinoma can secrete G-CSF and IL-6 at
quantified fold-changes and drive a systemic syndrome, which is a way the patient is harmed
that no axis of tumour escape covers.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **The things a surgeon can control do not change survival.** Treggiari et al. 2025, J Small
  Anim Pract, PMID 40281651: 89 dogs across four European institutions undergoing lung
  lobectomy for primary pulmonary carcinoma. Median survival 252 days, median
  progression-free interval 140 days, one/two/three-year survival 61% / 47% / 30%.
  **Presence of clinical signs, pleural effusion, completeness of surgical margins,
  histopathological features and the use of adjuvant chemotherapy did not influence
  survival.** What did: maximum tumour diameter >= 5 cm (median survival 284 vs 717 days) and
  histologically confirmed lymph node metastasis (162 vs 614 days). A complete margin and a
  course of chemotherapy are both measured, in dogs, not to move the endpoint.
* **The tumour's product can be the systemic problem.** Tamura et al. 2022, Vet Med Sci, PMID
  34935301: two dogs with solitary lung adenocarcinoma and neutrophilic leucocytosis (white
  cell counts 58,300/uL and 32,900/uL) with no clinical signs or fever. Quantitative real-time
  PCR on the resected tumours against normal lung showed **G-CSF up 6.7-fold and 19.7-fold**
  and **IL-6 up 30-fold and 1.9-fold**, with GM-CSF barely changed. White cell counts returned
  to normal after lobectomy in both. Postoperative survival 347 and 118 days.
* **The approach itself fails at a measured rate.** Scott et al. 2023, Vet Surg, PMID 36168280:
  30 dogs undergoing thoracoscopic-assisted lung lobectomy. Twelve intraoperative complications
  in 11 dogs, **6 requiring conversion to open thoracotomy** for adhesions (2), difficulty
  manipulating the lesion through the mini-thoracotomy (2) and acute oxygen desaturation (1).
  One-lung ventilation succeeded in only 4 of the 7 dogs in which it was attempted. Nineteen of
  23 neoplastic lesions were carcinoma; median lesion size 4.3 cm.
* **The tumour can be invisible to imaging and to the eye.** Ciriano et al. 2022, J S Afr Vet
  Assoc, PMID 35934912: a dog presenting with lung lobe torsion and pleural effusion in which CT
  showed **no pulmonary mass and no metastatic disease**, and there was **no macroscopic evidence
  of neoplasia intraoperatively**; grade 2 pulmonary papillary carcinoma was found only on
  histopathology of the excised lobe.

What is honestly OPEN and uncited
---------------------------------
No canine pulmonary carcinoma measurement of bypass signalling, stromal dependency, immune
evasion or metabolic dependency was found; those four routes carry ``no canine datum``.

Limitations
-----------
The cytokine anchor is **two dogs**, and the fold-changes are transcript levels in resected
tumour against normal lung, not circulating protein. The torsion case is one dog. PMID 40281651
is retrospective across four institutions with non-standardised adjuvant protocols, so its
chemotherapy negative is an absence of measured benefit in that cohort, not a demonstration
that no cytotoxic regimen could help.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_PULMONARY", "canine_pulmonary_ledger"]

_TREGGIARI = "PMID:40281651"
_CYTOKINE = "PMID:34935301"
_THORACOSCOPIC = "PMID:36168280"
_TORSION = "PMID:35934912"
_NO_CANINE_DATUM_PULMONARY = "no canine datum"

ESCAPE_UNIVERSE_PULMONARY: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "Surgical access fails intraoperatively",
        "Six of 30 thoracoscopic-assisted lobectomies required conversion to open thoracotomy "
        "-- adhesions, a lesion that would not pass through the mini-thoracotomy, acute oxygen "
        "desaturation -- and one-lung ventilation succeeded in only 4 of 7 attempts. The "
        "delivery problem for a surgical programme is mechanical, and it is measured.",
        "pharmacokinetic", _THORACOSCOPIC),
    EscapeRoute(
        "L2", "Antigen-directed target escape",
        "Loss of a surface antigen an antigen-directed agent would depend on. No such agent is "
        "used in the canine standard programme for this disease.",
        "target", _TREGGIARI),
    EscapeRoute(
        "L3", "Proliferative signalling bypass",
        "Reactivation of growth signalling downstream of a targeted agent. No canine pulmonary "
        "carcinoma pathway measurement exists.",
        "bypass", _NO_CANINE_DATUM_PULMONARY),
    EscapeRoute(
        "L4", "Adjuvant cytotoxics do not change the endpoint",
        "The apoptotic route a cytotoxic depends on: across 89 dogs, the **use of adjuvant "
        "chemotherapy did not influence survival**. Whatever resistance mechanism underlies "
        "that, the measured consequence is that adding the drug did not move the curve.",
        "apoptosis", _TREGGIARI),
    EscapeRoute(
        "L5", "Progression after complete resection",
        "Median progression-free interval 140 days against median survival 252 days: most dogs "
        "progress, and they progress early relative to their survival.",
        "phenotypic", _TREGGIARI),
    EscapeRoute(
        "L6", "Disease outside the resected lobe",
        "Completeness of surgical margins did not influence survival, so the disease that kills "
        "is not the disease the surgeon removed; and a carcinoma can be present with no mass on "
        "CT and no macroscopic abnormality at thoracotomy, found only on histopathology.",
        "sanctuary", _TREGGIARI + "+" + _TORSION),
    EscapeRoute(
        "L7", "Size and nodal status split the disease",
        "Maximum tumour diameter >= 5 cm (median survival 284 vs 717 days) and histologically "
        "confirmed lymph node metastasis (162 vs 614 days) each separate the cohort by 2.5- to "
        "3.8-fold, while histopathological features do not.",
        "heterogeneity", _TREGGIARI),
    EscapeRoute(
        "L8", "Pulmonary stromal support",
        "The lung stroma supports tumour survival. No canine measurement of stromal dependency "
        "in pulmonary carcinoma exists.",
        "microenvironment", _NO_CANINE_DATUM_PULMONARY),
    EscapeRoute(
        "L9", "Immune evasion in the lung",
        "No tumour-directed immune effector is engaged by lobectomy or conventional adjuvant "
        "cytotoxics. No canine pulmonary carcinoma measurement of immune evasion exists.",
        "immune", _NO_CANINE_DATUM_PULMONARY),
    EscapeRoute(
        "L10", "Metabolic dependency escape",
        "No metabolic dependency of canine pulmonary carcinoma is targeted, and none is measured "
        "in dogs.",
        "metabolic", _NO_CANINE_DATUM_PULMONARY),
    EscapeRoute(
        "L11", "Cytokine-secreting tumour driving a systemic syndrome",
        "Canine lung adenocarcinoma can secrete G-CSF (up 6.7- and 19.7-fold by qPCR) and IL-6 "
        "(up 30-fold) and drive neutrophilic leucocytosis of 32,900-58,300/uL in dogs with no "
        "other clinical signs. The tumour's product, not its mass, is the systemic disease, and "
        "it resolved only when the lobe came out.",
        "paraneoplastic", _CYTOKINE),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_PULMONARY}


def canine_pulmonary_ledger() -> ClosureLedger:
    """Escape closure of canine primary pulmonary carcinoma under lobectomy. OPEN."""
    closures = [
        RouteClosure(
            _U["L1"], ClosureStatus.PARTIAL,
            "conversion to open thoracotomy rescues the access failure in every reported case; "
            "the failure rate itself is not closed",
            Claim("pulmonary-conversion",
                  "12 intraoperative complications in 11 of 30 dogs, 6 requiring conversion to "
                  "open thoracotomy; 29 of 30 dogs survived to discharge, at a median of 47 hours.",
                  Provenance(Grade.MEASURED, source=_THORACOSCOPIC,
                             note="multi-institutional canine retrospective, 30 dogs; the rescue "
                             "is a more invasive version of the same operation, not a different "
                             "mechanism")),
            sites_open=("adhesions", "one-lung-ventilation-failure", "desaturation")),
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: lobectomy and conventional adjuvant cytotoxics depend on no surface "
            "antigen, so antigen loss cannot mediate escape from this programme",
            Claim("pulmonary-no-antigen-engaged",
                  "No antigen-directed agent is administered, so antigen loss has nothing to act "
                  "on.",
                  Provenance(Grade.DERIVED, source=_TREGGIARI,
                             note="derivational closure: closed by what the programme does not "
                             "use. It reopens the moment an antigen-directed arm is added.")),
        ),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L4"], ClosureStatus.OPEN,
            "none: the cytotoxic arm is measured not to change survival in this disease",
            Claim("pulmonary-chemo-negative",
                  "In 89 dogs, the use of adjuvant chemotherapy did not influence survival, nor "
                  "did completeness of margins, clinical signs, pleural effusion or "
                  "histopathological features.",
                  Provenance(Grade.MEASURED, source=_TREGGIARI,
                             note="a measured negative in a four-institution retrospective "
                             "cohort with non-standardised regimens; absence of benefit here, "
                             "not proof that no regimen could work")),
            sites_open=("chemoresistance-mechanism-unmeasured", "no-benefit-from-adjuvant")),
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none (progression precedes death by about 110 days on the medians)",
            Claim("pulmonary-pfi",
                  "Median progression-free interval 140 days; median survival 252 days; "
                  "three-year survival 30%.",
                  Provenance(Grade.MEASURED, source=_TREGGIARI,
                             note="89 dogs, four institutions, 2005-2022")),
            sites_open=("early-progression", "durability-ceiling")),
        RouteClosure(
            _U["L6"], ClosureStatus.OPEN,
            "none (the lethal disease is not the resected disease)",
            Claim("pulmonary-margins-irrelevant",
                  "Completeness of surgical margins did not influence survival in 89 dogs; and "
                  "grade 2 papillary carcinoma was diagnosed in a dog with no mass on CT and no "
                  "macroscopic lesion at surgery.",
                  Provenance(Grade.MEASURED, source=_TREGGIARI + "+" + _TORSION,
                             note="a cohort negative plus a single case of radiographically and "
                             "macroscopically occult disease")),
            sites_open=("occult-systemic-disease", "imaging-negative-primary")),
        RouteClosure(
            _U["L7"], ClosureStatus.OPEN,
            "none (the programme does not stratify by the variables that stratify outcome)",
            Claim("pulmonary-size-and-nodes",
                  "Tumour diameter >= 5 cm: median survival 284 vs 717 days. Histologically "
                  "confirmed nodal metastasis: 162 vs 614 days.",
                  Provenance(Grade.MEASURED, source=_TREGGIARI,
                             note="89 dogs; confidence intervals on these medians are wide "
                             "(95% CI 8-719 and 39-760 as reported)")),
            sites_open=("large-primary", "nodal-metastasis")),
        RouteClosure(_U["L8"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"], ClosureStatus.PARTIAL,
            "complete resection normalised the white cell count in both reported dogs, so "
            "removing the source closes the syndrome; unresectable disease has no such closure",
            Claim("pulmonary-cytokine",
                  "G-CSF transcript up 6.7-fold and 19.7-fold and IL-6 up 30-fold and 1.9-fold "
                  "against normal lung by qPCR; white cell counts 58,300 and 32,900/uL "
                  "normalising postoperatively; survival 347 and 118 days.",
                  Provenance(Grade.MEASURED, source=_CYTOKINE,
                             note="two dogs; transcript fold-change in resected tumour, not "
                             "circulating cytokine protein")),
            sites_open=("unresectable-cytokine-secreting-disease", "circulating-protein-unmeasured")),
    ]
    return ClosureLedger(
        "canine primary pulmonary carcinoma",
        "lung lobectomy (open or thoracoscopic-assisted), +/- adjuvant chemotherapy",
        tuple(closures),
    )
