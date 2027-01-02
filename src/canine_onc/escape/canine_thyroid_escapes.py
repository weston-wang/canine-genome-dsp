"""Canine thyroid carcinoma: a hand-built escape universe.

Report 475, completing the replacement of report 472's twelve templated universes.

**Twelve routes on twelve axes.** Two are new: ``mechanical``, because dogs with this tumour
die of airway compression before treatment finishes, and ``competing_mortality``, because in
a disease with an 802-day median survival in elderly dogs **most deaths are from something
else** -- which is measured, and which no taxonomy of tumour escape contains.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **Survival is long and chemotherapy is associated with dying sooner.** Enache et al. 2023,
  J Vet Intern Med, PMID 36852498: 144 dogs treated by thyroidectomy, overall median survival
  **802 days** (CI 723-1015), 77.4% surviving beyond 500 days. Competing-risks analysis found
  metastasis at admission raised thyroid-cancer-related fatality (HR 5.83, CI 1.56-21.78,
  P = .009), non-follicular carcinoma likewise (HR 4.17, CI 1.27-13.69, P = .018), and
  **administration of chemotherapy likewise (HR 3.45, CI 1.35-8.82, P = .01)**. Separately,
  thrombosis occurred in 40 dogs and raised the risk of **death from another cause**
  (HR 2.73, CI 1.18-6.35, P = .019).
* **Gross vascular invasion is survivable surgically.** Latifi et al. 2021, Vet Comp Oncol,
  PMID 33993605: 73 dogs with thyroid carcinoma **with gross vascular invasion** undergoing
  thyroidectomy at 10 hospitals. Intraoperative complications 6.8%, postoperative 16.4% (two
  major, leading to death). Locoregional recurrence in 7 (9.6%) at a median of 238 days;
  distant metastasis in 9 (12.3%) at a median of 375 days. Median overall survival 621 days
  and **median disease-specific survival not reached**, with one-year disease-specific
  survival 82.5%. **No variables were associated with disease-specific survival.** Of 39
  deaths, **19 were due to unrelated causes** and 10 of unknown cause, against 10 related to
  disease.
* **Non-resectable disease kills by obstruction, and the literature over-states its
  survival.** Tsimbas et al. 2019, Vet Radiol Ultrasound, PMID 30180282: 20 dogs given
  palliative hypofractionated radiotherapy for non-resectable thyroid carcinoma. Median
  longest tumour diameter **10 cm**; 19 of 20 (95%) had metastasis. **Three died of
  respiratory compromise before completing radiotherapy.** Only 5 of 20 achieved a local
  response. Median survival **170 days**, against the two years or more previously reported,
  and only achievement of complete or partial response predicted survival. The authors state
  that **previous studies may over-estimate survival** in advanced disease.

What is honestly OPEN and uncited
---------------------------------
No canine thyroid carcinoma measurement of drug exposure, bypass signalling, stromal
dependency, immune evasion or metabolic dependency was found: five routes carry the literal
source ``no canine datum``.

Limitations
-----------
PMID 36852498's chemotherapy hazard ratio is from a retrospective cohort and is almost
certainly **confounded by indication** -- dogs given chemotherapy were the ones judged to
need it. The route records the measurement and says so; it is not read as a demonstration
that chemotherapy causes harm. The palliative radiotherapy cohort is 20 dogs with stage IV
disease and clinical signs, so its 170-day median describes that selected population.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_THYROID", "canine_thyroid_ledger"]

_ENACHE = "PMID:36852498"
_LATIFI_THYROID = "PMID:33993605"
_TSIMBAS = "PMID:30180282"
_NO_CANINE_DATUM_THYROID = "no canine datum"

ESCAPE_UNIVERSE_THYROID: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "Drug exposure at the thyroid tumour",
        "Whatever systemic agent is given must reach the tumour. No canine thyroid carcinoma "
        "exposure measurement exists.",
        "pharmacokinetic", _NO_CANINE_DATUM_THYROID),
    EscapeRoute(
        "L2", "Antigen-directed target escape",
        "Loss of a surface antigen an antigen-directed agent would depend on. No such agent is "
        "used in the canine standard programme.",
        "target", _ENACHE),
    EscapeRoute(
        "L3", "Proliferative signalling bypass",
        "Reactivation of growth signalling downstream of a targeted agent. No canine thyroid "
        "carcinoma pathway measurement exists.",
        "bypass", _NO_CANINE_DATUM_THYROID),
    EscapeRoute(
        "L4", "Chemotherapy is associated with dying sooner",
        "The apoptotic route a cytotoxic depends on: in 144 dogs, administration of "
        "chemotherapy carried a hazard ratio of 3.45 (1.35-8.82, P = .01) for "
        "thyroid-cancer-related death. Whatever the resistance mechanism, the measured "
        "association runs the wrong way.",
        "apoptosis", _ENACHE),
    EscapeRoute(
        "L5", "Locoregional recurrence after complete excision",
        "Seven of 73 dogs (9.6%) recurred locoregionally at a median of 238 days after "
        "thyroidectomy, and 9 (12.3%) developed distant metastasis at a median of 375 days.",
        "phenotypic", _LATIFI_THYROID),
    EscapeRoute(
        "L6", "Gross vascular invasion and caval extension",
        "The tumour grows into the thyroid veins and beyond. This is the compartment a "
        "resection must follow the tumour into, and 73 dogs show it can be followed.",
        "sanctuary", _LATIFI_THYROID),
    EscapeRoute(
        "L7", "Non-follicular histology",
        "Non-follicular carcinoma carried a hazard ratio of 4.17 (1.27-13.69, P = .018) for "
        "thyroid-cancer-related death. One operation is applied to histologies with a "
        "four-fold difference in disease-specific hazard.",
        "heterogeneity", _ENACHE),
    EscapeRoute(
        "L8", "Thyroid stromal support",
        "The tumour stroma supports survival and invasion. No canine measurement of stromal "
        "dependency in thyroid carcinoma exists.",
        "microenvironment", _NO_CANINE_DATUM_THYROID),
    EscapeRoute(
        "L9", "Immune evasion",
        "No tumour-directed immune effector is engaged by thyroidectomy or radiotherapy. No "
        "canine thyroid carcinoma measurement of immune evasion exists.",
        "immune", _NO_CANINE_DATUM_THYROID),
    EscapeRoute(
        "L10", "Metabolic dependency escape",
        "No metabolic dependency of canine thyroid carcinoma is targeted, and none is measured "
        "in dogs.",
        "metabolic", _NO_CANINE_DATUM_THYROID),
    EscapeRoute(
        "L11", "Airway compression before treatment can act",
        "Non-resectable thyroid carcinoma reaches a median longest diameter of 10 cm, and three "
        "of 20 dogs died of respiratory compromise **before completing radiotherapy**. The "
        "tumour closes the airway faster than any programme opens it.",
        "mechanical", _TSIMBAS),
    EscapeRoute(
        "L12", "The dog dies of something else",
        "Of 39 deaths among 73 surgically treated dogs, 19 were from unrelated causes and 10 "
        "from unknown causes, against 10 related to disease; and tumour-associated thrombosis "
        "raised the risk of death from another cause (HR 2.73, P = .019). In an elderly "
        "population with an 802-day median survival, competing mortality is the route most "
        "often taken, and closing every tumour route would not close it.",
        "competing_mortality", _LATIFI_THYROID + "+" + _ENACHE),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_THYROID}


def canine_thyroid_ledger() -> ClosureLedger:
    """Escape closure of canine thyroid carcinoma under thyroidectomy. OPEN."""
    closures = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: thyroidectomy and radiotherapy depend on no surface antigen, so "
            "antigen loss cannot mediate escape from this programme",
            Claim("thyroid-no-antigen-engaged",
                  "No antigen-directed agent is administered, so antigen loss has nothing to "
                  "act on.",
                  Provenance(Grade.DERIVED, source=_ENACHE,
                             note="derivational closure: closed by what the programme does not "
                             "use. It reopens the moment an antigen-directed arm is added.")),
        ),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L4"], ClosureStatus.OPEN,
            "none: adding a cytotoxic is associated with a higher, not lower, disease-specific "
            "hazard",
            Claim("thyroid-chemo-hazard",
                  "Administration of chemotherapy carried HR 3.45 (95% CI 1.35-8.82, P = .01) "
                  "for thyroid-cancer-related death in 144 dogs on competing-risks analysis.",
                  Provenance(Grade.MEASURED, source=_ENACHE,
                             note="retrospective cohort; almost certainly confounded by "
                             "indication, since dogs given chemotherapy were those judged to "
                             "need it. Recorded as the measurement, not as causation.")),
            sites_open=("no-effective-cytotoxic-arm", "confounding-by-indication")),
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none (recurrence and metastasis both occur after complete excision)",
            Claim("thyroid-recurrence",
                  "Locoregional recurrence in 7 of 73 dogs (9.6%) at median 238 days; distant "
                  "metastasis in 9 (12.3%) at median 375 days.",
                  Provenance(Grade.MEASURED, source=_LATIFI_THYROID,
                             note="10-hospital canine retrospective cohort")),
            sites_open=("locoregional-recurrence", "distant-metastasis")),
        RouteClosure(
            _U["L6"], ClosureStatus.PARTIAL,
            "thyroidectomy follows the tumour into the vasculature: in 73 dogs with gross "
            "vascular invasion, median disease-specific survival was not reached and one-year "
            "disease-specific survival was 82.5%; perioperative harm is the residual",
            Claim("thyroid-vascular-invasion",
                  "73 dogs with gross vascular invasion: intraoperative complications 6.8%, "
                  "postoperative 16.4% including two deaths; median overall survival 621 days, "
                  "median disease-specific survival not reached, one-year disease-specific "
                  "survival 82.5%; no variable was associated with disease-specific survival.",
                  Provenance(Grade.MEASURED, source=_LATIFI_THYROID,
                             note="a route that is genuinely closable by surgery in dogs; the "
                             "cohort is selected for dogs taken to surgery")),
            sites_open=("perioperative-mortality", "unresectable-caval-extension")),
        RouteClosure(
            _U["L7"], ClosureStatus.OPEN,
            "none (the operation does not distinguish the histologies it treats)",
            Claim("thyroid-nonfollicular",
                  "Non-follicular carcinoma carried HR 4.17 (95% CI 1.27-13.69, P = .018) for "
                  "thyroid-cancer-related death in 144 dogs.",
                  Provenance(Grade.MEASURED, source=_ENACHE,
                             note="competing-risks analysis; non-follicular carcinoma was rare "
                             "in the cohort, so the confidence interval is wide")),
            sites_open=("non-follicular-histology",)),
        RouteClosure(_U["L8"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"], ClosureStatus.OPEN,
            "none: three of 20 dogs died of respiratory compromise before radiotherapy could "
            "finish",
            Claim("thyroid-airway",
                  "20 dogs with non-resectable thyroid carcinoma, median longest tumour "
                  "diameter 10 cm, 95% with metastasis; three died of respiratory compromise "
                  "before completing radiotherapy; median survival 170 days against two years "
                  "or more previously reported.",
                  Provenance(Grade.MEASURED, source=_TSIMBAS,
                             note="20 dogs, all with clinical signs and predominantly stage IV; "
                             "the authors' own conclusion is that earlier reports over-estimate "
                             "survival in advanced disease")),
            sites_open=("airway-obstruction", "time-to-treatment-effect")),
        RouteClosure(
            _U["L12"], ClosureStatus.OPEN,
            "none available to an anti-tumour programme: the competing cause is not the cancer",
            Claim("thyroid-competing-mortality",
                  "Of 39 deaths among 73 dogs, 19 were from unrelated causes and 10 of unknown "
                  "cause against 10 disease-related; thrombosis raised the hazard of death from "
                  "another cause (HR 2.73, 95% CI 1.18-6.35, P = .019).",
                  Provenance(Grade.MEASURED, source=_LATIFI_THYROID + "+" + _ENACHE,
                             note="two canine cohorts; 'unknown cause' in 10 of 39 limits how "
                             "sharply the competing fraction can be stated")),
            sites_open=("unrelated-mortality", "tumour-associated-thrombosis")),
    ]
    return ClosureLedger(
        "canine thyroid carcinoma (follicular and non-follicular; resectable and "
        "non-resectable)",
        "thyroidectomy where resectable; palliative or definitive radiotherapy where not",
        tuple(closures),
    )
