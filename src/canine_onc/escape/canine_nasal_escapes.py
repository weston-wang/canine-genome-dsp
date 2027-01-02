"""Canine nasal carcinoma: a hand-built escape universe.

Report 474. Replaces report 472's shared ten-axis template for this disease.

**Eleven routes on eleven axes**, one of them the ``iatrogenic`` axis introduced for oral
SCC in the same report: in canine nasal carcinoma the re-treatment route closes on toxicity
rather than on tumour biology, and the authors of the only re-irradiation series state they
could not tell the two apart.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **One anatomical variable beats every other prognostic factor.** Mizuno & Mori 2024, Open
  Vet J, PMID 39175976: 166 dogs with nasal tumours treated with megavoltage radiotherapy at
  one institution. Univariate analysis found survival differences for frontal sinus invasion
  (P = 0.007), **cribriform plate destruction (P < 0.001)**, lymph node metastasis (P = 0.003),
  adenocarcinoma versus SCC (P = 0.015) and carcinoma versus sarcoma (P = 0.04). On
  multivariate Cox regression **only cribriform plate destruction remained significant**
  (P = 0.004), and the authors propose a two-tier stage on that single CT finding. The route
  that matters is the tumour entering the cranial vault.
* **A targeted agent has real primary activity and does not convert it to survival.** Ehling
  et al. 2022, Vet Comp Oncol, PMID 34655275: a prospective, multi-centre Veterinary Radiation
  Therapy Oncology Group trial, 63 dogs from 10 sites. Overall response: toceranib alone 22%,
  radiotherapy alone 68.9%, toceranib + radiotherapy 79.4% (P = .011). Clinical benefit rate
  97.3% with the combination against 79.2% for radiotherapy alone (P = .036). Median survival
  298, 368 and 615 days respectively -- **not statistically significantly different
  (P = .0502)**. Toceranib has primary activity against canine nasal carcinoma; the response
  improves and the survival endpoint does not reach significance.
* **Delivery is measurable and measured not to predict outcome.** Mortier et al. 2023, J Vet
  Intern Med, PMID 37092693: dynamic contrast-enhanced CT in 24 dogs. Median fractional
  vascular volume 17.83 mL/100 g, blood flow 122.63 mL/100 g/min, transit time 8.91 s.
  Sarcomas had significantly lower blood flow and volume than carcinomas, and epithelial
  tumours shrank during radiotherapy while sarcomas grew. **Perfusion parameters were not
  correlated with survival.**
* **Re-treatment buys time at a cost that cannot be told apart from the disease.** Gieger et
  al. 2022, Vet Comp Oncol, PMID 35023604: 11 dogs re-irradiated with the same stereotactic
  protocol (10 Gy x 3) after progression. Clinical benefit fell from 10 of 11 (91%) after the
  first course to **5 of 11 (45%)** after the second. Adverse events after the second course
  affected **8 of 11 (73%)**: nasocutaneous or oronasal fistula (3), seizures (2), bacterial or
  fungal rhinitis (2), facial swelling (1). All 11 dogs died of progression, presumed
  radiotoxicity or declining quality of life, and the authors record that **in most cases it
  was difficult to discern between these conditions**.
* **Fractionation is not the lever.** Hayes et al. 2025, Vet Radiol Ultrasound, PMID 41047698:
  41 dogs on two palliative protocols, median survival 298 days (10 fractions) and 375 days
  (6 fractions); stratified for stage, **neither epistaxis at presentation nor the number of
  fractions was independently associated with survival**.

What is honestly OPEN and uncited
---------------------------------
No canine nasal carcinoma measurement of bypass signalling, apoptotic threshold, stromal
support or metabolic dependency was found; those four routes carry the literal source
``no canine datum``.

Limitations
-----------
PMID 39175976 pools nasal tumours of several histologies and the subtype comparisons are
univariate. The re-irradiation series is 11 dogs. The toceranib trial was non-randomised with
owner's discretion determining arm allocation and historical controls for radiotherapy alone,
so its P = .0502 for survival should not be read as a null result from a randomised design.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_NASAL", "canine_nasal_ledger"]

_MIZUNO = "PMID:39175976"
_VRTOG = "PMID:34655275"
_PERFUSION = "PMID:37092693"
_REIRRAD = "PMID:35023604"
_PALLIATIVE = "PMID:41047698"
_NO_CANINE_DATUM_NASAL = "no canine datum"

ESCAPE_UNIVERSE_NASAL: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "Tumour perfusion, measured and not prognostic",
        "Drug and oxygen delivery depend on perfusion, which dynamic contrast-enhanced CT "
        "measures in dogs (median blood flow 122.63 mL/100 g/min, vascular volume 17.83 "
        "mL/100 g). Carcinomas are better perfused than sarcomas and shrink during "
        "radiotherapy while sarcomas grow -- yet no perfusion parameter correlated with "
        "survival. The access variable is real, measurable, and does not explain outcome.",
        "pharmacokinetic", _PERFUSION),
    EscapeRoute(
        "L2", "Receptor-target escape under toceranib",
        "Toceranib has primary activity against canine nasal carcinoma (22% response as a "
        "single agent), so a receptor target is engaged; disease that does not respond, or "
        "stops responding, escapes it.",
        "target", _VRTOG),
    EscapeRoute(
        "L3", "Downstream signalling bypass",
        "Reactivation downstream of the receptors toceranib inhibits. No canine nasal carcinoma "
        "measurement of this bypass exists.",
        "bypass", _NO_CANINE_DATUM_NASAL),
    EscapeRoute(
        "L4", "Carcinoma apoptotic threshold",
        "Cells survive the apoptotic signal radiotherapy depends on. No canine nasal carcinoma "
        "measurement of this threshold exists.",
        "apoptosis", _NO_CANINE_DATUM_NASAL),
    EscapeRoute(
        "L5", "Progression after clinical benefit",
        "Clinical benefit is reached in about 90% of dogs and then lost: progression-free "
        "survival 173-243 days on palliative protocols, and clinical benefit falls to 45% on "
        "re-treatment.",
        "phenotypic", _REIRRAD + "+" + _PALLIATIVE),
    EscapeRoute(
        "L6", "Cribriform plate destruction into the cranial vault",
        "The tumour destroys the cribriform plate and enters the cranial vault. Across 166 dogs "
        "this was the ONLY independent negative prognostic factor on multivariate analysis "
        "(P = 0.004), outweighing frontal sinus invasion, nodal metastasis and histological "
        "subtype. The compartment the tumour reaches is the one radiotherapy must spare.",
        "sanctuary", _MIZUNO),
    EscapeRoute(
        "L7", "Histological subtype decides the response to radiation",
        "Adenocarcinoma and squamous cell carcinoma differed significantly in survival "
        "(P = 0.015), as did carcinoma and sarcoma (P = 0.04); during radiotherapy epithelial "
        "tumours decreased in volume while sarcomas increased. One treatment protocol is applied "
        "to tumours that respond to it in opposite directions.",
        "heterogeneity", _MIZUNO + "+" + _PERFUSION),
    EscapeRoute(
        "L8", "Nasal stromal and inflammatory support",
        "Chronic rhinitis and stromal remodelling accompany these tumours. No canine measurement "
        "of stromal dependency in nasal carcinoma exists.",
        "microenvironment", _NO_CANINE_DATUM_NASAL),
    EscapeRoute(
        "L9", "Immune evasion in the nasal cavity",
        "No tumour-directed immune effector is engaged by radiotherapy or toceranib. No canine "
        "nasal carcinoma measurement of immune evasion exists.",
        "immune", _NO_CANINE_DATUM_NASAL),
    EscapeRoute(
        "L10", "Metabolic dependency escape",
        "No metabolic dependency of canine nasal carcinoma is targeted, and none is measured in "
        "dogs.",
        "metabolic", _NO_CANINE_DATUM_NASAL),
    EscapeRoute(
        "L11", "Radiotoxicity indistinguishable from progression",
        "Re-irradiation caused adverse events in 8 of 11 dogs (73%) -- fistula, seizures, "
        "rhinitis -- and every dog died of progression, presumed radiotoxicity or declining "
        "quality of life, which the authors could not tell apart in most cases. The retreatment "
        "route is bounded by harm, and the harm wears the disease's clinical signs.",
        "iatrogenic", _REIRRAD),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_NASAL}


def canine_nasal_ledger() -> ClosureLedger:
    """Escape closure of canine nasal carcinoma under radiotherapy +/- toceranib. OPEN."""
    closures = [
        RouteClosure(
            _U["L1"], ClosureStatus.OPEN,
            "none, and the measured delivery parameter does not predict who fails",
            Claim("nasal-perfusion",
                  "DCECT in 24 dogs: median blood volume 17.83 mL/100 g, blood flow 122.63 "
                  "mL/100 g/min, transit time 8.91 s; sarcomas significantly lower than "
                  "carcinomas; perfusion parameters not correlated with survival.",
                  Provenance(Grade.MEASURED, source=_PERFUSION,
                             note="prospective canine cross-sectional study, 24 dogs; the "
                             "negative on survival is the load-bearing part")),
            sites_open=("perfusion-heterogeneity", "no-link-from-perfusion-to-outcome")),
        RouteClosure(
            _U["L2"], ClosureStatus.PARTIAL,
            "toceranib engages the target with measured primary activity and raises response and "
            "clinical benefit; it does not reach a significant survival difference",
            Claim("nasal-toceranib",
                  "VRTOG prospective multi-centre trial, 63 dogs: response 22% (toceranib), "
                  "68.9% (RT), 79.4% (toceranib + RT), P = .011; clinical benefit 97.3% vs "
                  "79.2%, P = .036; median survival 298 / 368 / 615 days, P = .0502.",
                  Provenance(Grade.MEASURED, source=_VRTOG,
                             note="prospective and multi-centre but non-randomised, with arm by "
                             "owner's discretion and historical radiotherapy controls; P = .0502 "
                             "is not a null from a randomised design")),
            sites_open=("non-responding-disease", "survival-endpoint-not-significant")),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none (benefit is reached and then lost; more fractions do not extend it)",
            Claim("nasal-progression",
                  "Progression-free survival 173 days (40 Gy / 10 fractions) and 243 days "
                  "(36 Gy / 6 fractions); stratified for stage, fractionation was not "
                  "independently associated with survival.",
                  Provenance(Grade.MEASURED, source=_PALLIATIVE,
                             note="single-institution retrospective comparison, 41 dogs")),
            sites_open=("progression-after-benefit", "fractionation-is-not-the-lever")),
        RouteClosure(
            _U["L6"], ClosureStatus.OPEN,
            "none (the cranial vault is the structure the plan must spare)",
            Claim("nasal-cribriform",
                  "In 166 dogs treated with megavoltage radiotherapy, cribriform plate "
                  "destruction was the only significant independent negative prognostic factor "
                  "on multivariate Cox regression (P = 0.004).",
                  Provenance(Grade.MEASURED, source=_MIZUNO,
                             note="single-institution retrospective cohort, 166 dogs, 2015-2019; "
                             "the multivariate survivor among four univariate candidates")),
            sites_open=("cranial-vault-extension", "frontal-sinus-invasion")),
        RouteClosure(
            _U["L7"], ClosureStatus.OPEN,
            "none (one protocol is applied across subtypes that respond oppositely)",
            Claim("nasal-subtype",
                  "Adenocarcinoma vs SCC P = 0.015 and carcinoma vs sarcoma P = 0.04 for "
                  "survival; during radiotherapy epithelial tumours decreased in volume while "
                  "sarcomas increased (P = 0.01 for volume change).",
                  Provenance(Grade.MEASURED, source=_MIZUNO + "+" + _PERFUSION,
                             note="univariate in the large cohort; the volume-change direction is "
                             "from the 24-dog prospective study")),
            sites_open=("sarcoma-subtype", "subtype-specific-protocols-absent")),
        RouteClosure(_U["L8"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"], ClosureStatus.OPEN,
            "none (the harm is caused by the only available salvage)",
            Claim("nasal-reirradiation-harm",
                  "Re-irradiation with 10 Gy x 3: clinical benefit fell from 91% to 45%; adverse "
                  "events in 8 of 11 dogs (73%), including three fistulae and two seizure cases; "
                  "the authors could not discern progression from radiotoxicity in most deaths.",
                  Provenance(Grade.MEASURED, source=_REIRRAD,
                             note="11 dogs; the inability to separate toxicity from progression "
                             "is the authors' own statement and bounds what any salvage claim "
                             "here can assert")),
            sites_open=("fistula", "neurotoxicity", "cause-of-death-unresolvable")),
    ]
    return ClosureLedger(
        "canine nasal carcinoma (non-lymphomatous intranasal tumours)",
        "megavoltage or stereotactic radiotherapy, +/- toceranib phosphate",
        tuple(closures),
    )
