"""Canine oral squamous cell carcinoma: a hand-built escape universe.

Report 474, continuing report 473's replacement of report 472's shared ten-axis template.

**Twelve routes on eleven axes.** The sanctuary axis carries two (bone and regional node,
which are different compartments reached by different means) and there is a new
``iatrogenic`` axis, because in this disease the treatment destroys the structure the
tumour sits in at a measured rate, and the destruction is not a side effect of a
separate therapy -- it is the mechanism by which the local treatment fails.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **The local treatment kills the bone.** Gualtieri et al. 2024, Radiat Res, PMID 39478420:
  98 dogs given stereotactic body radiotherapy for oral tumours (37 malignant melanoma, 18
  SCC, 43 soft tissue sarcoma). Osteoradionecrosis and oronasal fistula occurred in
  **23 of 81 (28.4%)** and were **significantly associated with tumour type, SCC**
  (P = 0.006). SCC local progression-free survival was 253 days; overall median survival
  270 days. Independently, Maeda et al. 2026, Am J Vet Res, PMID 41330080: 14 dogs given
  accelerated twice-daily fractionated radiotherapy (42-49 Gy in 10-14 fractions) for
  locally advanced gingival SCC reached a 93% response rate, median progression-free
  survival 222 days and median overall survival 322 days, with **oronasal fistula recorded
  as the grade 4 toxicity**.
* **Treating the nodes made it worse.** Same SBRT cohort: lymph node metastasis **and the
  use of elective nodal irradiation** were each associated with **shorter** progression-free
  and overall survival. The obvious closure for the nodal route is measured, in dogs, not to
  work.
* **The ablative field has an edge, and the edge is a size.** Simčič et al. 2020, Vet Comp
  Oncol, PMID 31419028: electrochemotherapy with intravenous bleomycin in 12 dogs with
  non-tonsillar oral SCC gave a 90.9% response rate (8 complete, 2 partial), but overall
  recurrence was 27.3%, and **every dog with a tumour smaller than 1-2 cm achieved complete
  remission without recurrence**. The drug reaches what the electric field covers.
* **"Oral SCC" contains a curable disease and a lethal one.** Sharma et al. 2021, Vet Surg,
  PMID 33772819: 25 **juvenile** dogs (under two years) treated with surgery alone, 24 of 25
  with complete histological margins, **no recurrence and no metastasis in any dog**, median
  follow-up 1556 days, and **median disease-specific survival not reached**. Against 322 days
  for locally advanced gingival SCC in adults, the same histological diagnosis spans at least
  a five-fold difference in outcome.
* **A virus can supply the field.** Szczepanek et al. 2024, Vet Radiol Ultrasound, PMID
  38769634: a three-year-old border collie with canine papillomavirus type 1 oral papillomas
  **resistant to standard of care** developed lesions consistent with SCC in the same oral
  cavity, requiring both tumour-directed (45 Gy) and field-directed (27 Gy) irradiation.

What is honestly OPEN and uncited
---------------------------------
No canine oral SCC measurement of bypass signalling, apoptotic threshold, stromal support or
metabolic dependency was found. Those four routes are named and carry the literal source
``no canine datum``.

Limitations
-----------
The juvenile cohort (PMID 33772819) is a selected surgical series with no metastatic disease
at presentation, so its excellent outcome is partly a staging artefact and partly biology,
and this universe does not separate the two. The papillomavirus anchor is a single case. The
SBRT cohort pools three tumour types and the SCC subgroup is 18 dogs.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_ORAL_SCC", "canine_oral_scc_ledger"]

_SBRT = "PMID:39478420"
_ACCEL = "PMID:41330080"
_ECT_ORAL = "PMID:31419028"
_JUVENILE = "PMID:33772819"
_PAPILLOMA = "PMID:38769634"
_NO_CANINE_DATUM_ORAL_SCC = "no canine datum"

ESCAPE_UNIVERSE_ORAL_SCC: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "Ablative field edge measured as a tumour size",
        "Electrochemotherapy delivers bleomycin only where the electric field reaches: every "
        "canine oral SCC under 1-2 cm reached complete remission without recurrence, while "
        "overall recurrence was 27.3%. The therapeutic boundary is a dimension, not a dose.",
        "pharmacokinetic", _ECT_ORAL),
    EscapeRoute(
        "L2", "Antigen-directed target escape",
        "Loss of a surface antigen that an antigen-directed agent would depend on. No such "
        "agent is used in the canine standard programme for this disease.",
        "target", _SBRT),
    EscapeRoute(
        "L3", "Proliferative signalling bypass",
        "Reactivation of growth signalling downstream of whatever a targeted agent would "
        "inhibit. No canine oral SCC pathway measurement exists.",
        "bypass", _NO_CANINE_DATUM_ORAL_SCC),
    EscapeRoute(
        "L4", "Carcinoma apoptotic threshold",
        "Cells survive the apoptotic signal that radiation and bleomycin depend on. No canine "
        "oral SCC measurement of this threshold exists.",
        "apoptosis", _NO_CANINE_DATUM_ORAL_SCC),
    EscapeRoute(
        "L5", "Local recurrence after complete response",
        "Complete remission is reached and then lost: 27.3% recurrence after "
        "electrochemotherapy, and median progression-free survival of 222-253 days after "
        "definitive or stereotactic radiotherapy.",
        "phenotypic", _ECT_ORAL + "+" + _ACCEL),
    EscapeRoute(
        "L6", "Mandibular and maxillary bone",
        "Gingival SCC arises in and invades the maxilla and mandible (T2-T3 in 13 of 14 dogs "
        "in one series). The tumour's compartment is bone, which neither a surface-ablative "
        "technique nor a conservative excision addresses.",
        "sanctuary", _ACCEL),
    EscapeRoute(
        "L7", "Juvenile versus adult disease",
        "Twenty-five dogs under two years treated by surgery alone had no recurrence and no "
        "metastasis, with median disease-specific survival not reached at 1556 days' median "
        "follow-up, against 322 days for locally advanced adult gingival SCC. One histological "
        "name covers at least a five-fold difference in outcome.",
        "heterogeneity", _JUVENILE + "+" + _ACCEL),
    EscapeRoute(
        "L8", "Stromal and inflammatory support",
        "The oral stroma supports tumour survival and invasion. No canine oral SCC measurement "
        "of stromal dependency exists.",
        "microenvironment", _NO_CANINE_DATUM_ORAL_SCC),
    EscapeRoute(
        "L9", "Failure to clear a transforming virus",
        "Canine papillomavirus type 1 oral papillomas resistant to standard of care progressed "
        "to lesions consistent with SCC in the same oral cavity: an immune failure to clear a "
        "virus supplied the field the carcinoma arose in.",
        "immune", _PAPILLOMA),
    EscapeRoute(
        "L10", "Metabolic dependency escape",
        "No metabolic dependency of canine oral SCC is targeted by this programme, and none is "
        "measured in dogs.",
        "metabolic", _NO_CANINE_DATUM_ORAL_SCC),
    EscapeRoute(
        "L11", "Regional lymph node",
        "Lymph node metastasis was associated with shorter progression-free and overall "
        "survival in 98 dogs -- and so, separately, was elective nodal irradiation, the "
        "treatment intended to close this route.",
        "sanctuary", _SBRT),
    EscapeRoute(
        "L12", "Osteoradionecrosis and oronasal fistula",
        "The radiation that controls the tumour destroys the bone it sits in: osteoradionecrosis "
        "or oronasal fistula in 23 of 81 dogs (28.4%), significantly associated with SCC "
        "specifically (P = 0.006), and recorded as grade 4 toxicity in a second series. The "
        "local programme fails by breaking the compartment rather than by the tumour escaping.",
        "iatrogenic", _SBRT + "+" + _ACCEL),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_ORAL_SCC}


def canine_oral_scc_ledger() -> ClosureLedger:
    """Escape closure of canine oral SCC under its best local programme. OPEN."""
    closures = [
        RouteClosure(
            _U["L1"], ClosureStatus.PARTIAL,
            "electrochemotherapy closes the route for tumours under 1-2 cm; above that size the "
            "field edge is the failure",
            Claim("oralscc-ect-size",
                  "ECT with IV bleomycin in 12 dogs: 90.9% response (8 CR, 2 PR), overall "
                  "recurrence 27.3%, and every tumour under 1-2 cm in CR without recurrence.",
                  Provenance(Grade.MEASURED, source=_ECT_ORAL,
                             note="canine case series, 12 dogs; the size threshold is the "
                             "authors' own observation and is not a fitted cut-point")),
            sites_open=("tumours-above-2cm", "bone-involving-disease")),
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: surgery, radiotherapy and intravenous bleomycin depend on no surface "
            "antigen, so antigen loss cannot mediate escape from this programme",
            Claim("oralscc-no-antigen-engaged",
                  "No antigen-directed agent is administered, so antigen loss has nothing to "
                  "act on.",
                  Provenance(Grade.DERIVED, source=_SBRT,
                             note="derivational closure: closed by what the programme does not "
                             "use. It reopens the moment an antigen-directed arm is added.")),
        ),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none (response is reached and then lost)",
            Claim("oralscc-recurrence",
                  "Recurrence 27.3% after ECT; median progression-free survival 222 days "
                  "(accelerated fractionated RT) and 253 days (SBRT, SCC subgroup).",
                  Provenance(Grade.MEASURED, source=_ECT_ORAL + "+" + _ACCEL + "+" + _SBRT,
                             note="three canine series, two of them small")),
            sites_open=("local-recurrence", "durability-ceiling")),
        RouteClosure(
            _U["L6"], ClosureStatus.OPEN,
            "none meeting the bar (maxillectomy or mandibulectomy addresses bone surgically "
            "but the radiotherapy that treats unresectable disease necrotises it)",
            Claim("oralscc-bone",
                  "Tumours staged T2 or T3 in 13 of 14 dogs with locally advanced gingival SCC, "
                  "located in maxilla (12) or mandible (2).",
                  Provenance(Grade.MEASURED, source=_ACCEL,
                             note="canine series, 14 dogs; staging by WHO criteria")),
            sites_open=("bone-invasion", "unresectable-maxillary-disease")),
        RouteClosure(
            _U["L7"], ClosureStatus.OPEN,
            "none (the programme does not distinguish the subtypes it is applied to)",
            Claim("oralscc-juvenile",
                  "25 juvenile dogs, surgery alone, 24 of 25 complete margins, no recurrence or "
                  "metastasis, median disease-specific survival not reached at 1556 days' median "
                  "follow-up; adult locally advanced gingival SCC median overall survival 322 "
                  "days.",
                  Provenance(Grade.MEASURED, source=_JUVENILE + "+" + _ACCEL,
                             note="two canine series compared across papers, not within one "
                             "cohort; the juvenile series excluded metastatic disease")),
            sites_open=("adult-locally-advanced-disease", "subtype-not-separated-by-programme")),
        RouteClosure(_U["L8"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L9"], ClosureStatus.OPEN,
            "none (no antiviral or immune arm in the standard programme)",
            Claim("oralscc-papilloma",
                  "CPV-1 oral papillomas resistant to standard of care progressed to lesions "
                  "consistent with SCC; the whole oral cavity required irradiation alongside the "
                  "tumour.",
                  Provenance(Grade.MEASURED, source=_PAPILLOMA,
                             note="single canine case; establishes the sequence occurred, not "
                             "its frequency")),
            sites_open=("papillomavirus-field", "immune-clearance-failure")),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"], ClosureStatus.OPEN,
            "none: the intended closure (elective nodal irradiation) is itself associated with "
            "shorter survival",
            Claim("oralscc-nodal",
                  "In a cohort of 98 dogs of which only 18 had oral squamous cell carcinoma "
                  "(37 melanoma, 43 soft tissue sarcoma), both lymph node metastasis and the "
                  "use of elective nodal irradiation were associated with shorter "
                  "progression-free and overall survival.",
                  Provenance(Grade.MEASURED, source=_SBRT,
                             note="a measured negative on the closing strategy itself; the "
                             "association with ENI may be confounded by indication, which the "
                             "retrospective design cannot separate")),
            sites_open=("nodal-metastasis", "elective-nodal-irradiation-harm")),
        RouteClosure(
            _U["L12"], ClosureStatus.OPEN,
            "none (the toxicity is caused by the treatment and scales with it)",
            Claim("oralscc-osteoradionecrosis",
                  "Osteoradionecrosis or oronasal fistula in 23 of 81 dogs (28.4%), significantly "
                  "associated with tumour type SCC (P = 0.006); oronasal fistula was the grade 4 "
                  "toxicity in a second series.",
                  Provenance(Grade.MEASURED, source=_SBRT + "+" + _ACCEL,
                             note="the rate is measured across three pooled tumour types with "
                             "SCC carrying the association; this is a harm of the programme, not "
                             "an escape by the tumour")),
            sites_open=("bone-necrosis", "fistula-formation")),
    ]
    return ClosureLedger(
        "canine oral squamous cell carcinoma (non-tonsillar, gingival and juvenile)",
        "wide surgical excision where resectable; definitive or stereotactic radiotherapy, or "
        "electrochemotherapy with bleomycin, where not",
        tuple(closures),
    )
