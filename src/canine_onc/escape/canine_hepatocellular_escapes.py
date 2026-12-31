"""Canine hepatocellular carcinoma: a hand-built escape universe.

Report 475. **Twelve routes on twelve axes**, with ``detection`` (the presenting emergency is
shared with a disease twenty times more lethal) and ``iatrogenic`` (the exposure manoeuvre has
its own measured complication rate).

Its signature route is one no template could produce: **block the hepatic artery and the
tumour recruits collateral supply from five named arteries in 72% of dogs.**

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **Arterial embolisation works, and the tumour reroutes.** Kadowaki et al. 2026, Am J Vet Res,
  PMID 42567185: 18 dogs with massive hepatocellular carcinoma treated by **transcatheter
  arterial embolisation**, all with histopathological confirmation before treatment. Partial
  response 9 of 18 (50.0%), stable disease 6 of 18 (33.3%), progressive disease 1 of 18 (5.6%);
  two dogs (11.1%) died within two weeks. Median tumour volume change, excluding those two,
  **-32.6%**. Median survival **447 days**. **Extrahepatic collateral arterial supply was
  identified in 13 of 18 (72.2%)** -- left phrenic 27.8%, gastroepiploic 22.2%, right phrenic
  22.2%, pancreatic 16.7%, mesenteric 5.6% -- with two feeding vessels in 16.7% and three in
  5.6%. Complications were mild diarrhoea 77.8%, anorexia 61.1%, mild anaemia 16.7% and acute
  gallbladder infarction 11.1% (both asymptomatic).
* **The emergency presentation hides a twenty-fold prognostic difference.** Reist et al. 2022,
  J Am Vet Med Assoc, PMID 36355453: **200 dogs** from 19 referral hospitals undergoing liver
  lobectomy for spontaneous haemoperitoneum from a ruptured liver mass. Histopathology was
  well-differentiated hepatocellular carcinoma **36%** (72/200), benign 27.5%, haemangiosarcoma
  **25.5%**, other malignant 11%. Overall survival 356 days, and by category **897 days (HCC),
  905 (benign), 45 (haemangiosarcoma) and 109 (other malignant)**. Increased ALT predicted
  **longer** survival -- 644 days against 63 with normal values.
* **Resection is survivable and bloody.** Foster et al. 2026, Vet Surg, PMID 40762420: 70 dogs
  undergoing right divisional hepatic lobectomy. **Intraoperative complications in 38 of 70
  (54.3%) and blood transfusion in 15 (21.4%)**, with perioperative mortality 2.9% and 30-day
  mortality 12.1%; survival differed by the need for advanced haemodynamic support (P = .004).
  HCC was 52.9% of diagnoses, with one-, two- and three-year survival of **77%, 55% and 12%**
  -- against 35.3%, 48.8% and 65.8% lost to follow-up at those points.
* **The access manoeuvre has its own price.** Dean et al. 2020, J Small Anim Pract, PMID
  32077119: 31 dogs in which **diaphragmotomy** was used to expose hepatobiliary lesions, HCC
  the commonest diagnosis (10/31). Perioperative mortality 9.7%; postoperative complications in
  **19 of 28 survivors (67.9%)**, of which **7 of 28 (25.0%) were attributable or likely
  attributable to the diaphragmotomy itself**, all resolving without further surgery.

What is honestly OPEN and uncited
---------------------------------
No canine hepatocellular measurement of bypass signalling, apoptotic threshold, stromal
dependency, immune evasion or metabolic dependency was found: five routes carry ``no canine
datum``.

Limitations
-----------
PMID 40762420 reports **65.8% loss to follow-up at three years**, so its 12% three-year
survival is unreliable and the route says so. The embolisation series is 18 dogs at two
Japanese centres with no comparison arm. PMID 36355453's ALT finding is a marker of
hepatocellular rather than vascular origin, not a protective effect, and is recorded that way.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_HEPATOCELLULAR", "canine_hepatocellular_ledger"]

_TAE = "PMID:42567185"
_RUPTURED = "PMID:36355453"
_LOBECTOMY = "PMID:40762420"
_DIAPHRAGM = "PMID:32077119"
_NO_CANINE_DATUM_HCC = "no canine datum"

ESCAPE_UNIVERSE_HEPATOCELLULAR: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "Extrahepatic collateral arterial supply",
        "Embolising the hepatic artery removes one supply and the tumour is fed by others: "
        "extrahepatic collaterals were identified in 13 of 18 dogs (72.2%) from the left phrenic "
        "(27.8%), gastroepiploic (22.2%), right phrenic (22.2%), pancreatic (16.7%) and "
        "mesenteric (5.6%) arteries, two vessels in 16.7% and three in 5.6%. The delivery route "
        "is cut and the tumour re-plumbs.",
        "pharmacokinetic", _TAE),
    EscapeRoute(
        "L2", "Antigen-directed target escape",
        "Loss of a surface antigen an antigen-directed agent would depend on. No such agent is "
        "used in dogs with this disease.",
        "target", _LOBECTOMY),
    EscapeRoute(
        "L3", "Proliferative signalling bypass",
        "Reactivation of growth signalling downstream of a targeted agent. No canine "
        "hepatocellular pathway measurement exists.",
        "bypass", _NO_CANINE_DATUM_HCC),
    EscapeRoute(
        "L4", "Hepatocellular apoptotic threshold",
        "Cells survive the ischaemic and apoptotic insult embolisation depends on: one of 18 "
        "dogs progressed outright and six were merely stable. No canine measurement of the "
        "threshold itself exists.",
        "apoptosis", _TAE),
    EscapeRoute(
        "L5", "Regrowth after devascularisation or resection",
        "A second embolisation was needed in 11.1% and lobectomy after embolisation in 22.2% of "
        "treated dogs; after right divisional lobectomy three-year survival for HCC was 12%, "
        "though with 65.8% lost to follow-up.",
        "phenotypic", _TAE + "+" + _LOBECTOMY),
    EscapeRoute(
        "L6", "Massive disease and multilobar involvement",
        "Massive HCC occupies a lobe and abuts the great vessels, which is what makes right "
        "divisional resection the operation with a 54.3% intraoperative complication rate.",
        "sanctuary", _LOBECTOMY),
    EscapeRoute(
        "L7", "Well-differentiated against other malignant histology",
        "Among ruptured liver masses, well-differentiated HCC reached 897 days while other "
        "malignant tumours reached 109 and haemangiosarcoma 45 -- and the three are "
        "indistinguishable at presentation.",
        "heterogeneity", _RUPTURED),
    EscapeRoute(
        "L8", "Hepatic stromal support",
        "The hepatic microenvironment supports tumour survival, including after ischaemic "
        "insult. No canine measurement of stromal dependency in HCC exists.",
        "microenvironment", _NO_CANINE_DATUM_HCC),
    EscapeRoute(
        "L9", "Immune evasion in the liver",
        "No tumour-directed immune effector is engaged by lobectomy or embolisation. No canine "
        "hepatocellular measurement of immune evasion exists.",
        "immune", _NO_CANINE_DATUM_HCC),
    EscapeRoute(
        "L10", "Metabolic dependency escape",
        "No metabolic dependency of canine hepatocellular carcinoma is targeted, and none is "
        "measured in dogs.",
        "metabolic", _NO_CANINE_DATUM_HCC),
    EscapeRoute(
        "L11", "A bleeding liver mass is four diseases at once",
        "A dog presenting with spontaneous haemoperitoneum from a liver mass has a 36% chance of "
        "well-differentiated HCC (897 days), 27.5% benign (905 days), 25.5% haemangiosarcoma (45 "
        "days) and 11% other malignant (109 days). The decision to operate is taken before "
        "anyone knows which, across a twenty-fold prognostic range.",
        "detection", _RUPTURED),
    EscapeRoute(
        "L12", "Exposure and haemostasis cost their own complications",
        "Right divisional lobectomy caused intraoperative complications in 54.3% of dogs and "
        "transfusion in 21.4%, with 30-day mortality 12.1%; and where diaphragmotomy was used "
        "for exposure, 25.0% of survivors had complications attributable to the manoeuvre "
        "itself. Reaching the tumour is a measured harm.",
        "iatrogenic", _LOBECTOMY + "+" + _DIAPHRAGM),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_HEPATOCELLULAR}


def canine_hepatocellular_ledger() -> ClosureLedger:
    """Escape closure of canine hepatocellular carcinoma. OPEN."""
    closures = [
        RouteClosure(
            _U["L1"], ClosureStatus.OPEN,
            "none: a second embolisation reached some collaterals in 11.1% of dogs, but "
            "collateral recruitment itself is not closed",
            Claim("hcc-collaterals",
                  "Extrahepatic collateral arterial supply in 13 of 18 dogs (72.2%) from five "
                  "named arteries, with two feeding vessels in 16.7% and three in 5.6%; a second "
                  "transcatheter embolisation was performed in 2 of 18 (11.1%).",
                  Provenance(Grade.MEASURED, source=_TAE,
                             note="18 dogs, CT-identified collaterals, per-vessel percentages; "
                             "a mechanism of escape from a delivery-blocking therapy, measured "
                             "anatomically in dogs")),
            sites_open=("phrenic-supply", "gastroepiploic-supply", "pancreatic-supply",
                        "mesenteric-supply")),
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: lobectomy and arterial embolisation depend on no surface antigen, so "
            "antigen loss cannot mediate escape from this programme",
            Claim("hcc-no-antigen-engaged",
                  "No antigen-directed agent is administered, so antigen loss has nothing to act "
                  "on.",
                  Provenance(Grade.DERIVED, source=_LOBECTOMY,
                             note="derivational closure: closed by what the programme does not "
                             "use. It reopens the moment an antigen-directed arm is added.")),
        ),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L4"], ClosureStatus.PARTIAL,
            "embolisation achieved partial response in 50.0% and stable disease in 33.3%, with a "
            "median volume change of -32.6%; complete response was not reached in any dog",
            Claim("hcc-tae-response",
                  "18 dogs: partial response 9 (50.0%), stable disease 6 (33.3%), progressive "
                  "disease 1 (5.6%), two deaths within two weeks (11.1%); median tumour volume "
                  "change -32.6% excluding those two; median survival 447 days.",
                  Provenance(Grade.MEASURED, source=_TAE,
                             note="18 dogs with pretreatment histopathological confirmation; no "
                             "comparison arm, and response measured as CT volume change")),
            sites_open=("no-complete-response", "progressive-disease-fraction")),
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none (regrowth drives repeat embolisation and salvage lobectomy)",
            Claim("hcc-regrowth",
                  "Second embolisation in 11.1% and hepatic lobectomy after embolisation in "
                  "22.2%, with 2 of 18 embolised dogs (11.1%) dead within two weeks of the "
                  "procedure; one-, two- and three-year survival after right divisional "
                  "lobectomy 77%, 55% and 12%.",
                  Provenance(Grade.MEASURED, source=_TAE + "+" + _LOBECTOMY,
                             note="the three-year figure is unreliable: 65.8% of that cohort was "
                             "lost to follow-up by three years, which the authors report")),
            sites_open=("local-regrowth", "follow-up-loss")),
        RouteClosure(
            _U["L6"], ClosureStatus.PARTIAL,
            "right divisional lobectomy reaches massive disease with 2.9% perioperative "
            "mortality; the 54.3% intraoperative complication rate is the residual",
            Claim("hcc-resection-reach",
                  "70 dogs: intraoperative complications 38/70 (54.3%), transfusion 15 (21.4%), "
                  "no intraoperative deaths, perioperative mortality 2.9%, 30-day mortality "
                  "12.1%; no surgical method was associated with greater complication risk.",
                  Provenance(Grade.MEASURED, source=_LOBECTOMY,
                             note="multi-institutional canine retrospective; the authors "
                             "conclude the perioperative mortality risk is lower than previously "
                             "considered")),
            sites_open=("intraoperative-haemorrhage", "advanced-haemodynamic-support")),
        RouteClosure(
            _U["L7"], ClosureStatus.OPEN,
            "none (the operation is the same across histologies that differ twenty-fold)",
            Claim("hcc-histology-spread",
                  "Among 200 dogs with ruptured liver masses: well-differentiated HCC 897 days, "
                  "benign 905, haemangiosarcoma 45, other malignant 109, overall 356.",
                  Provenance(Grade.MEASURED, source=_RUPTURED,
                             note="19 referral hospitals; the distribution of histopathology for "
                             "ruptured liver masses had not previously been reported")),
            sites_open=("haemangiosarcoma-misattribution", "other-malignant-histology")),
        RouteClosure(_U["L8"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"], ClosureStatus.PARTIAL,
            "63.5% of ruptured liver masses prove to be HCC or benign with ~900-day survival, so "
            "operating is usually right; the 25.5% that are haemangiosarcoma are not "
            "distinguishable beforehand",
            Claim("hcc-presentation-ambiguity",
                  "Of 200 dogs, 36% well-differentiated HCC and 27.5% benign (63.5% combined, "
                  "both ~900-day survival) against 25.5% haemangiosarcoma at 45 days; increased "
                  "ALT marked 644-day against 63-day survival.",
                  Provenance(Grade.MEASURED, source=_RUPTURED,
                             note="the ALT association marks hepatocellular rather than vascular "
                             "origin: it is a diagnostic signal, not a protective effect")),
            sites_open=("haemangiosarcoma-fraction", "no-preoperative-discrimination")),
        RouteClosure(
            _U["L12"], ClosureStatus.OPEN,
            "none: the harm is intrinsic to reaching the tumour",
            Claim("hcc-access-harm",
                  "Intraoperative complications in 54.3% of 70 dogs with transfusion in 21.4% "
                  "and 30-day mortality 12.1%; and in 31 dogs where diaphragmotomy aided "
                  "exposure, 19 of 28 survivors (67.9%) had postoperative complications, 7 of 28 "
                  "(25.0%) attributable to the diaphragmotomy, all resolving non-surgically.",
                  Provenance(Grade.MEASURED, source=_LOBECTOMY + "+" + _DIAPHRAGM,
                             note="two canine cohorts; the diaphragmotomy series is 31 dogs and "
                             "its attributable complications all resolved without surgery")),
            sites_open=("haemorrhage", "pneumothorax-from-exposure")),
    ]
    return ClosureLedger(
        "canine hepatocellular carcinoma (massive and ruptured presentations)",
        "hepatic lobectomy where resectable; transcatheter arterial embolisation where massive "
        "or non-resectable",
        tuple(closures),
    )
