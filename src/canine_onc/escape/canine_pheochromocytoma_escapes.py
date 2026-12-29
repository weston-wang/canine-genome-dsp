"""Canine pheochromocytoma: a hand-built escape universe.

Report 475. **Twelve routes on twelve axes** -- ``paraneoplastic`` for the catecholamines,
``iatrogenic`` for the operation, and ``mechanical`` for spontaneous rupture.

This is the one disease in the package whose dominant escape route is **the treatment
itself**, and the one where a forward path genuinely closes it: stereotactic body
radiotherapy resolved clinical signs in 8 of 8 dogs without anaesthetic complication,
including seven with caval invasion, where adrenalectomy carries a 13% failure to reach
discharge.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **The operation is the risk, and it is quantified in 302 dogs.** Piegols et al. 2023, Vet
  Comp Oncol, PMID 37652746: a nine-institution cohort of 302 dogs undergoing unilateral
  adrenalectomy for primary adrenal tumours. **87% survived to discharge**, with a
  tumour-related survival time of **3.96 years** and **postoperative complications in 25%**.
  Increased surgical time (P = 0.002) raised perioperative mortality; postoperative
  pancreatitis (P = 0.025) and aspiration pneumonia (P < 0.001) lowered overall survival.
* **The standard pretreatment does nothing, measured twice.** Same study: **phenoxybenzamine
  pretreatment had no effect on perioperative mortality** -- 37 of 45 (82%) not pretreated
  reached discharge against 50 of 59 (85%) pretreated (P = 0.730) -- and the authors state the
  findings **challenge the previously reported benefit**. Independently, Willette et al. 2024,
  Can Vet J (PMID 39649740, PMC11618959; no DOI is registered for this article), compared 65
  dogs at five hospitals and found peak and lowest arterial pressures, durations of
  hypertension and hypotension and arrhythmia rates no different between groups, with
  **more hypertensive episodes (P = 0.01) in the pretreated dogs**.
* **A non-surgical local therapy closes the perioperative route.** Linder et al. 2023, Vet
  Comp Oncol, PMID 36149359: **8 dogs** treated with stereotactic body radiotherapy in lieu of
  adrenalectomy. **Seven of 8 had caval tumour invasion, three with extension into the right
  atrium**, and three presented with acute haemoabdomen. After SBRT **all 8 had complete
  resolution of clinical signs** and reduced urine normetanephrine/creatinine ratio and/or
  tumour size, with **no significant anaesthetic complications** and acute toxicity limited to
  grade I gastrointestinal signs in three dogs resolving within 1-2 days. Five of 8 were alive
  at a median follow-up of 25.8 months.
* **These tumours rupture.** Traverson et al. 2023, J Am Vet Med Assoc, PMID 37734721: 59 dogs
  (and 3 cats) undergoing adrenalectomy after **spontaneous adrenal rupture** with acute
  haemorrhage; pheochromocytoma accounted for **38%** of diagnoses. 34% of operations were
  emergent; **short-term (<= 14 day) complication rate 42% and mortality 21%**. Overall median
  survival 574 days, or 900 days censoring short-term mortality, and **no relationship was
  found between histopathological diagnosis and survival**.

What is honestly OPEN and uncited
---------------------------------
No canine pheochromocytoma measurement of drug exposure, bypass signalling, apoptotic
threshold, clonal heterogeneity, stromal dependency, immune evasion or metabolic dependency
was found: seven routes carry the literal source ``no canine datum``.

Limitations
-----------
The SBRT series is **8 dogs at one hospital**, diagnosed by cytology and/or urine
normetanephrine ratio rather than uniformly by histology, with no comparison arm; it shows
the perioperative route can be avoided, not that long-term tumour control matches surgery.
PMID 37652746 and PMID 37734721 pool adrenocortical tumours with pheochromocytomas, and only
the phenoxybenzamine analysis is pheochromocytoma-specific. PMID 37734721 includes three cats,
whose data are not used here.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_PHEOCHROMOCYTOMA", "canine_pheochromocytoma_ledger"]

_PIEGOLS = "PMID:37652746"
_WILLETTE = "PMID:39649740"
_SBRT_ADRENAL = "PMID:36149359"
_RUPTURE = "PMID:37734721"
_NO_CANINE_DATUM_PHEO = "no canine datum"

ESCAPE_UNIVERSE_PHEOCHROMOCYTOMA: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "Drug exposure at the adrenal tumour",
        "Any systemic agent must reach the adrenal tumour. No canine pheochromocytoma exposure "
        "measurement exists.",
        "pharmacokinetic", _NO_CANINE_DATUM_PHEO),
    EscapeRoute(
        "L2", "Antigen-directed target escape",
        "Loss of a surface antigen an antigen-directed agent would depend on. No such agent is "
        "used in dogs with this disease.",
        "target", _PIEGOLS),
    EscapeRoute(
        "L3", "Proliferative signalling bypass",
        "Reactivation of growth signalling downstream of a targeted agent. No canine "
        "pheochromocytoma pathway measurement exists.",
        "bypass", _NO_CANINE_DATUM_PHEO),
    EscapeRoute(
        "L4", "Chromaffin apoptotic threshold",
        "Cells survive the apoptotic signal a cytotoxic would depend on. No canine "
        "pheochromocytoma measurement of this threshold exists.",
        "apoptosis", _NO_CANINE_DATUM_PHEO),
    EscapeRoute(
        "L5", "Regrowth or progression after local treatment",
        "Disease progresses after adrenalectomy or radiotherapy; three of eight irradiated dogs "
        "had died by a median follow-up of 25.8 months.",
        "phenotypic", _SBRT_ADRENAL),
    EscapeRoute(
        "L6", "Caval invasion and right atrial extension",
        "Pheochromocytomas invade the caudal vena cava and can extend into the right atrium -- "
        "seven of eight dogs in one series, three reaching the atrium. The compartment is the "
        "great vessels, which is also what makes resection dangerous.",
        "sanctuary", _SBRT_ADRENAL),
    EscapeRoute(
        "L7", "Clonal heterogeneity within the adrenal mass",
        "Deposits may differ in secretory behaviour or treatment sensitivity. No canine "
        "measurement of such heterogeneity in pheochromocytoma exists.",
        "heterogeneity", _NO_CANINE_DATUM_PHEO),
    EscapeRoute(
        "L8", "Adrenal stromal and vascular support",
        "The adrenal microenvironment supports tumour growth and its vascularity. No canine "
        "measurement of stromal dependency exists.",
        "microenvironment", _NO_CANINE_DATUM_PHEO),
    EscapeRoute(
        "L9", "Immune evasion",
        "No tumour-directed immune effector is engaged by adrenalectomy or radiotherapy. No "
        "canine pheochromocytoma measurement of immune evasion exists.",
        "immune", _NO_CANINE_DATUM_PHEO),
    EscapeRoute(
        "L10", "Metabolic dependency escape",
        "No metabolic dependency of canine chromaffin tumour cells is targeted, and none is "
        "measured in dogs.",
        "metabolic", _NO_CANINE_DATUM_PHEO),
    EscapeRoute(
        "L11", "Unpredictable catecholamine secretion",
        "The tumour secretes catecholamines, producing hypertension, arrhythmia and "
        "intraoperative cardiovascular instability measurable as urine "
        "normetanephrine/creatinine ratio. The standard blockade intended to control it -- "
        "phenoxybenzamine -- was measured in 302 dogs to make no difference to survival to "
        "discharge and in 65 dogs to give no cardiovascular benefit, with MORE hypertensive "
        "episodes.",
        "paraneoplastic", _PIEGOLS + "+" + _WILLETTE),
    EscapeRoute(
        "L12", "The operation is the dominant risk",
        "Thirteen per cent of dogs did not survive to discharge after adrenalectomy and 25% had "
        "postoperative complications; after spontaneous rupture, short-term complication and "
        "mortality rates were 42% and 21%. In this disease the programme kills more reliably "
        "than the tumour does in the near term.",
        "iatrogenic", _PIEGOLS + "+" + _RUPTURE),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_PHEOCHROMOCYTOMA}


def canine_pheochromocytoma_ledger() -> ClosureLedger:
    """Escape closure of canine pheochromocytoma under adrenalectomy or SBRT. OPEN."""
    closures = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: adrenalectomy and radiotherapy depend on no surface antigen, so "
            "antigen loss cannot mediate escape from this programme",
            Claim("pheo-no-antigen-engaged",
                  "No antigen-directed agent is administered, so antigen loss has nothing to "
                  "act on.",
                  Provenance(Grade.DERIVED, source=_PIEGOLS,
                             note="derivational closure: closed by what the programme does not "
                             "use. It reopens the moment an antigen-directed arm is added.")),
        ),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none (progression occurs after both local modalities)",
            Claim("pheo-progression",
                  "Five of eight dogs treated with SBRT were alive at a median follow-up of "
                  "25.8 months; tumour-related survival after adrenalectomy was 3.96 years.",
                  Provenance(Grade.MEASURED, source=_SBRT_ADRENAL + "+" + _PIEGOLS,
                             note="8 dogs and 302 dogs respectively; the two cohorts are not "
                             "comparable and no survival comparison is asserted")),
            sites_open=("local-progression", "distant-progression")),
        RouteClosure(
            _U["L6"], ClosureStatus.PARTIAL,
            "stereotactic radiotherapy reached caval and right-atrial disease in seven of eight "
            "dogs, with clinical signs resolving in all eight; durable tumour control at that "
            "site is unproven",
            Claim("pheo-caval",
                  "Seven of eight dogs had caval tumour invasion, three with extension into the "
                  "right atrium; after SBRT all eight had complete resolution of clinical signs "
                  "and reduced urine normetanephrine/creatinine ratio and/or tumour size.",
                  Provenance(Grade.MEASURED, source=_SBRT_ADRENAL,
                             note="8 dogs, single hospital, no comparison arm; diagnosis by "
                             "cytology and/or urine normetanephrine ratio rather than uniformly "
                             "by histology")),
            sites_open=("durable-caval-control", "right-atrial-thrombus")),
        RouteClosure(_U["L7"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L8"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"], ClosureStatus.OPEN,
            "none: the blockade used for this purpose was measured twice to give no benefit",
            Claim("pheo-phenoxybenzamine-null",
                  "Phenoxybenzamine pretreatment had no effect on perioperative mortality -- 37 "
                  "of 45 (82%) untreated versus 50 of 59 (85%) pretreated surviving to "
                  "discharge (P = 0.730) -- and in a separate 65-dog comparison gave no "
                  "cardiovascular benefit, with more hypertensive episodes (P = 0.01) in the "
                  "pretreated group.",
                  Provenance(Grade.MEASURED, source=_PIEGOLS + "+" + _WILLETTE,
                             note="two independent canine cohorts, both retrospective, agreeing "
                             "on a null and one finding harm; the authors of the larger study "
                             "state their findings challenge the previously reported benefit")),
            sites_open=("catecholamine-surge", "intraoperative-instability",
                        "no-effective-blockade-shown")),
        RouteClosure(
            _U["L12"], ClosureStatus.PARTIAL,
            "stereotactic radiotherapy closes the perioperative route by not operating: 8 of 8 "
            "dogs, 7 with caval invasion, had no significant anaesthetic complications and only "
            "grade I gastrointestinal toxicity resolving in 1-2 days",
            Claim("pheo-sbrt-avoids-the-operation",
                  "Against 13% failure to reach discharge and 25% postoperative complications "
                  "after adrenalectomy in 302 dogs (and 21% short-term mortality after "
                  "rupture), SBRT in 8 dogs produced no significant anaesthetic complications "
                  "and acute toxicity limited to grade I gastrointestinal signs in three dogs.",
                  Provenance(Grade.MEASURED, source=_SBRT_ADRENAL + "+" + _PIEGOLS,
                             note="a genuine forward path on canine data, and the clearest case "
                             "in this package of a route closed by declining the standard "
                             "programme rather than by improving it. 8 dogs against 302 is a "
                             "sample-size asymmetry the closure does not hide.")),
            sites_open=("sample-size-8", "long-term-control-unproven")),
    ]
    return ClosureLedger(
        "canine pheochromocytoma (adrenal medullary chromaffin tumour)",
        "unilateral adrenalectomy; stereotactic body radiotherapy where surgery is declined or "
        "the tumour is non-resectable",
        tuple(closures),
    )
