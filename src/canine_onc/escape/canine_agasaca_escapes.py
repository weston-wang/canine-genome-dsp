"""Canine apocrine gland anal sac adenocarcinoma (AGASACA): a hand-built escape universe.

Report 475, the last of report 472's twelve templated universes to be replaced.

**Thirteen routes on twelve axes** -- the most of any cancer in the package. The sanctuary
axis carries two (the iliosacral nodes and the untreated primary are separate compartments
reached by separate treatments), plus ``paraneoplastic`` for hypercalcaemia, ``mechanical``
for obstruction and ``iatrogenic`` for the late neurological toxicity of nodal irradiation.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **Hypercalcaemia costs more survival than metastasis does.** Gordon 2026, Vet Surg, PMID
  41192467: **74 dogs** undergoing AGASACA excision, each margin classified R0 or R1. The R0
  rate was 75.7%, and **an R1 margin raised local recurrence with an odds ratio of 23
  (P < .0001)**. Overall median survival after surgery was **25 months (95% CI 21-33)**, but
  **7.5 months with preoperative hypercalcaemia (P = .012)** -- a more than three-fold
  reduction, larger than for metastatic disease (17 months, P = .005) or lymphovascular
  invasion (21 months, P = .021). Mitotic count (P = .0069) and absence of adjunct therapy
  (P = .0247) also shortened survival.
* **Irradiating the nodes controls them and changes the dogs' gait.** Martin et al. 2025, Vet
  Comp Oncol, PMID 40110661: **25 dogs** given stereotactic body radiotherapy to metastatic
  sacroiliac nodes. Median survival **451 days** and median event-free survival 246 days, with
  **stage not significantly affecting survival (P = 0.31)**; higher dose per fraction and
  higher total dose were positive prognostic factors (P = 0.0035, 0.0047), with 6-7.5 Gy per
  fraction to 30-37.5 Gy total outperforming other protocols. Best response complete in 21%,
  partial 58%, stable 17%. Only 3 dogs (12%) progressed in the treated nodes -- but **8 dogs
  (32%) had recurrence of their primary anal sac mass, which radiation had not treated**, and
  **12 dogs experienced hind-limb gait changes during the late radiation effects period**,
  cause undetermined. **Resolution of hypercalcaemia in 5 dogs was inconsistent and
  transient.**
* **It is usually already in the nodes, and the cytotoxic arm is unproven.** Cino & Martano
  2024, Vet Sci, PMID 39728969 (review): across recent studies **23.4-83% of dogs have
  iliosacral nodal metastases and 2.1-31% distant metastases at first presentation**, bilateral
  involvement 4-20%, and **16-53% present with paraneoplastic hypercalcaemia**; median survival
  15-28 months with surgery and adjuvant therapy against **6.9-8.7 months with chemotherapy
  alone**, the highest (22-32 months) where radiotherapy was used. Repasy et al. 2022, Top
  Companion Anim Med, PMID 35792243 (review): AGASACA is about 17% of perianal malignancies and
  one of the commonest causes of paraneoplastic hypercalcaemia; clinical signs arise mostly
  from **mechanical obstruction by the primary or by enlarged metastatic nodes**; and **a
  significant role for adjuvant chemotherapy has not been clearly demonstrated**.

What is honestly OPEN and uncited
---------------------------------
No canine AGASACA measurement of drug exposure, bypass signalling, apoptotic threshold,
stromal dependency, immune evasion or metabolic dependency was found: six routes carry the
literal source ``no canine datum``.

Limitations
-----------
Two of the four anchors are **reviews**, so the wide ranges (23.4-83% nodal metastasis,
16-53% hypercalcaemia) are summaries across heterogeneous studies rather than single
measurements, and they are graded as such -- a range that wide is itself a statement about how
poorly the denominator is known. The SBRT series is 25 dogs with no comparison arm, and the
cause of its late gait changes is explicitly unknown, so that route names an effect without a
mechanism.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_AGASACA", "canine_agasaca_ledger"]

_MARGINS = "PMID:41192467"
_SBRT_NODES = "PMID:40110661"
_CINO = "PMID:39728969"
_REPASY = "PMID:35792243"
_NO_CANINE_DATUM_AGASACA = "no canine datum"

ESCAPE_UNIVERSE_AGASACA: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "Drug exposure at the anal sac and iliosacral nodes",
        "Any systemic agent must reach both the perianal primary and the sublumbar nodes. No "
        "canine AGASACA exposure measurement exists.",
        "pharmacokinetic", _NO_CANINE_DATUM_AGASACA),
    EscapeRoute(
        "L2", "Antigen-directed target escape",
        "Loss of a surface antigen an antigen-directed agent would depend on. No such agent is "
        "used in dogs with this disease.",
        "target", _MARGINS),
    EscapeRoute(
        "L3", "Proliferative signalling bypass",
        "Reactivation of growth signalling downstream of a targeted agent. No canine AGASACA "
        "pathway measurement exists.",
        "bypass", _NO_CANINE_DATUM_AGASACA),
    EscapeRoute(
        "L4", "The cytotoxic arm has never been shown to work",
        "Chemotherapy alone reaches 6.9-8.7 months against 15-28 months for surgery with "
        "adjuvant therapy, and a significant role for adjuvant chemotherapy has not been clearly "
        "demonstrated -- while absence of adjunct therapy did shorten survival (P = .0247). The "
        "apoptotic route is neither closed nor cleanly measured.",
        "apoptosis", _CINO + "+" + _REPASY + "+" + _MARGINS),
    EscapeRoute(
        "L5", "Local recurrence set by the margin",
        "An R1 margin raised the odds of local recurrence 23-fold (P < .0001) against R0, and R0 "
        "was achieved in 75.7% of 74 dogs. Recurrence here is a property of the excision, not of "
        "an acquired phenotype.",
        "phenotypic", _MARGINS),
    EscapeRoute(
        "L6", "Iliosacral and sublumbar lymph nodes",
        "Between 23.4% and 83% of dogs have iliosacral nodal metastases at first presentation, "
        "and the nodes are a compartment requiring their own extirpation or irradiation.",
        "sanctuary", _CINO),
    EscapeRoute(
        "L7", "Lymphovascular invasion and mitotic rate",
        "Lymphovascular invasion on histopathology shortened survival to 21 months (P = .021) "
        "and mitotic count was independently prognostic (P = .0069): the same operation is "
        "applied to tumours with measurably different behaviour.",
        "heterogeneity", _MARGINS),
    EscapeRoute(
        "L8", "Perianal stromal support",
        "The perianal stroma supports invasion. No canine measurement of stromal dependency in "
        "AGASACA exists.",
        "microenvironment", _NO_CANINE_DATUM_AGASACA),
    EscapeRoute(
        "L9", "Immune evasion",
        "No tumour-directed immune effector is engaged by excision, nodal extirpation or "
        "radiotherapy. No canine AGASACA measurement of immune evasion exists.",
        "immune", _NO_CANINE_DATUM_AGASACA),
    EscapeRoute(
        "L10", "Metabolic dependency escape",
        "No metabolic dependency of canine AGASACA is targeted, and none is measured in dogs.",
        "metabolic", _NO_CANINE_DATUM_AGASACA),
    EscapeRoute(
        "L11", "The primary that nodal treatment does not touch",
        "Where radiotherapy was directed at metastatic nodes, only 12% of treated nodes "
        "progressed but **32% of dogs recurred in the primary anal sac mass the radiation never "
        "treated**. Closing one compartment leaves the other open.",
        "sanctuary", _SBRT_NODES),
    EscapeRoute(
        "L12", "Paraneoplastic hypercalcaemia",
        "Between 16% and 53% of dogs present hypercalcaemic, and preoperative hypercalcaemia cut "
        "median survival from 25 months to 7.5 (P = .012) -- a larger effect than metastatic "
        "disease. When nodal radiotherapy was given, resolution of hypercalcaemia in 5 dogs was "
        "inconsistent and transient. The calcium is a cause of death, not just a marker.",
        "paraneoplastic", _MARGINS + "+" + _SBRT_NODES + "+" + _CINO),
    EscapeRoute(
        "L13", "Hind-limb gait changes after nodal irradiation",
        "Twelve of 25 dogs (48%) irradiated to the sacroiliac nodes developed hind-limb gait "
        "changes during the late radiation effects period, and the authors state the cause "
        "requires further investigation. The nodal closure is bought at a neurological price "
        "that is measured and unexplained.",
        "iatrogenic", _SBRT_NODES),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_AGASACA}


def canine_agasaca_ledger() -> ClosureLedger:
    """Escape closure of canine AGASACA under surgery with adjuvant therapy. OPEN."""
    closures = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: excision, nodal extirpation and radiotherapy depend on no surface "
            "antigen, so antigen loss cannot mediate escape from this programme",
            Claim("agasaca-no-antigen-engaged",
                  "No antigen-directed agent is administered, so antigen loss has nothing to act "
                  "on.",
                  Provenance(Grade.DERIVED, source=_MARGINS,
                             note="derivational closure: closed by what the programme does not "
                             "use. It reopens the moment an antigen-directed arm is added.")),
        ),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L4"], ClosureStatus.OPEN,
            "none: chemotherapy alone performs worst of the reported options and adjuvant benefit "
            "is not clearly demonstrated",
            Claim("agasaca-chemo-unproven",
                  "Median survival 6.9-8.7 months with chemotherapy alone against 15-28 months "
                  "for surgery with adjuvant therapy and 22-32 months where radiotherapy was "
                  "used; a significant role for adjuvant chemotherapy has not been clearly "
                  "demonstrated; absence of adjunct therapy shortened survival (P = .0247).",
                  Provenance(Grade.MEASURED, source=_CINO + "+" + _REPASY + "+" + _MARGINS,
                             note="the survival ranges come from two REVIEWS summarising "
                             "heterogeneous studies; only the P = .0247 adjunct-therapy result is "
                             "from a single primary cohort, and 'adjunct therapy' there pools "
                             "chemotherapy with radiotherapy")),
            sites_open=("no-demonstrated-cytotoxic-benefit", "adjuvant-arm-unresolved")),
        RouteClosure(
            _U["L5"], ClosureStatus.PARTIAL,
            "complete excision closes the local route in the 75.7% of dogs in whom R0 is achieved; "
            "an R1 margin raises recurrence odds 23-fold",
            Claim("agasaca-margins",
                  "R0 margin classification achieved in 75.7% of 74 dogs; an R1 classification "
                  "was associated with local recurrence at an odds ratio of 23 (P < .0001); "
                  "overall median survival 25 months (95% CI 21-33).",
                  Provenance(Grade.MEASURED, source=_MARGINS,
                             note="single-centre canine retrospective cohort; the R scheme is "
                             "applied to the histopathology report, so it reflects what the "
                             "pathologist saw rather than a measured residual burden")),
            sites_open=("R1-excisions", "incompletely-excised-disease")),
        RouteClosure(
            _U["L6"], ClosureStatus.PARTIAL,
            "nodal extirpation or stereotactic radiotherapy controls the iliosacral nodes -- only "
            "12% of irradiated nodes progressed -- but a quarter to four-fifths of dogs already "
            "have them involved at presentation",
            Claim("agasaca-nodal",
                  "23.4-83% of dogs have iliosacral nodal metastases at first presentation; after "
                  "SBRT to those nodes, progression of a treated node occurred in 3 of 25 dogs "
                  "(12%) at 157, 498 and 644 days, with median survival 451 days and stage not "
                  "significantly affecting it (P = 0.31).",
                  Provenance(Grade.MEASURED, source=_CINO + "+" + _SBRT_NODES,
                             note="the prevalence range is from a review across heterogeneous "
                             "studies and is too wide to use as a rate; the 12% progression "
                             "figure is from 25 dogs in one centre")),
            sites_open=("nodal-metastasis-at-presentation", "distant-metastasis")),
        RouteClosure(
            _U["L7"], ClosureStatus.OPEN,
            "none (the programme does not stratify by the histological features that predict "
            "outcome)",
            Claim("agasaca-histology",
                  "Lymphovascular invasion reduced median survival to 21 months (P = .021) and "
                  "mitotic count was prognostic (P = .0069) among 74 dogs.",
                  Provenance(Grade.MEASURED, source=_MARGINS,
                             note="74 dogs, single centre; both are histopathological variables "
                             "available only after the operation")),
            sites_open=("lymphovascular-invasion", "high-mitotic-count")),
        RouteClosure(_U["L8"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"], ClosureStatus.OPEN,
            "none: treating the nodes leaves the primary, and 32% of dogs recurred there",
            Claim("agasaca-untreated-primary",
                  "Eight of 25 dogs (32%) had recurrence of their primary anal sac masses, which "
                  "were not treated by the radiation directed at the metastatic nodes.",
                  Provenance(Grade.MEASURED, source=_SBRT_NODES,
                             note="25 dogs; a compartment left open by the choice of target, not "
                             "by a biological escape")),
            sites_open=("untreated-primary-tumour",)),
        RouteClosure(
            _U["L12"], ClosureStatus.OPEN,
            "none meeting the bar: tumour-directed radiotherapy resolved the hypercalcaemia only "
            "inconsistently and transiently in the five dogs where it was assessed",
            Claim("agasaca-hypercalcaemia",
                  "16-53% of dogs present hypercalcaemic; preoperative hypercalcaemia reduced "
                  "median survival from 25 months to 7.5 (P = .012), a larger reduction than "
                  "metastatic disease (17 months) or lymphovascular invasion (21 months); "
                  "resolution of hypercalcaemia after nodal SBRT was inconsistent and transient "
                  "in 5 dogs.",
                  Provenance(Grade.MEASURED, source=_MARGINS + "+" + _SBRT_NODES + "+" + _CINO,
                             note="the 7.5-month figure is from 74 dogs at one centre; the "
                             "16-53% prevalence is a review range; the resolution observation is "
                             "5 dogs and is reported by the authors as inconsistent")),
            sites_open=("refractory-hypercalcaemia", "renal-consequences-unmeasured")),
        RouteClosure(
            _U["L13"], ClosureStatus.OPEN,
            "none: the mechanism of the late gait change is undetermined, so nothing can be "
            "directed at it",
            Claim("agasaca-late-gait-change",
                  "Twelve of 25 dogs (48%) irradiated to the metastatic sacroiliac lymph nodes "
                  "experienced hind-limb gait changes during the late radiation effects period; "
                  "the authors state more investigation is needed to determine the cause.",
                  Provenance(Grade.MEASURED, source=_SBRT_NODES,
                             note="an effect measured without a mechanism: 25 dogs, single "
                             "centre, cause explicitly undetermined. A route cannot be closed "
                             "against a mechanism nobody has named.")),
            sites_open=("lumbosacral-neurotoxicity", "mechanism-unknown")),
    ]
    return ClosureLedger(
        "canine apocrine gland anal sac adenocarcinoma",
        "excision of the primary with iliosacral lymphadenectomy; adjuvant radiotherapy or "
        "stereotactic body radiotherapy to metastatic nodes",
        tuple(closures),
    )
