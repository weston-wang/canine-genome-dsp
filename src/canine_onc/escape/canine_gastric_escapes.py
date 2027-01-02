"""Canine gastric and intestinal carcinoma: a hand-built escape universe.

Report 474. Replaces report 472's shared ten-axis template for this disease.

**Twelve routes on twelve axes.** Two axes are new here and neither belongs to a taxonomy of
tumour escape: ``detection``, because this carcinoma is measured to be present in dogs with no
clinical signs at all, and ``germline``, because its heritability in the affected breed is
measured at 0.53 -- curing every tumour would not lower the breed's incidence. The germline
route is the best-quantified number in this disease and the template could never have
produced it.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **Heritability is measured, and it is high.** Hugen et al. 2025, Vet Sci, PMID 39852893:
  gastric carcinoma in Belgian Shepherd dogs in the Netherlands, birth cohort 2000-2010 with
  pedigree analysis of **338 cases and 159 controls**. Ten-year cumulative incidence **4.7% in
  the Tervueren and 2.1% in the Groenendael** variety, no sex predilection. Odds of gastric
  carcinoma **5.0 (95% CI 2.4-11.0)** where at least one parent was affected versus unaffected.
  **Heritability 0.53 (SE 0.15).** Because it is late-onset, dogs are usually bred before they
  are diagnosed.
* **It is routinely occult.** Cândido et al. 2021, Acta Vet Scand, PMID 33563310: 27 Belgian
  Shepherds over five years old endoscoped prospectively, 16 with signs of gastric disease and
  11 without. Gastric carcinoma was found in **6 of 27 -- including 2 of the 11 dogs with no
  clinical signs**. Carcinoma was associated with **mucous metaplasia (P = 0.024)** and
  **glandular dysplasia (P = 0.006)** but **not with mucosal atrophy (P = 1)**; the odds ratio
  for vomiting was 9.9 (P = 0.016) only when glandular dysplasia was present. The authors
  conclude it can develop as occult disease and that extensive endoscopic screening of
  asymptomatic dogs is unrealistic.
* **One name covers a three-fold difference in survival.** Kijan et al. 2023, Animals, PMID
  37174569: biopsies from **61 dogs with confirmed gastric carcinoma** (45 Tervueren, 16
  Groenendael) classified two ways. Laurén: 29 diffuse (48%) and 32 intestinal (52%). WHO: 30
  tubular and 31 other. **Median survival 61 days for the diffuse (and tubular) type against
  182 days for the intestinal (and non-tubular) type.** Mean age at diagnosis differed
  significantly between varieties: Groenendael 10.1 +/- 2.01 years, Tervueren 8.5 +/- 1.90.

What is honestly OPEN and uncited
---------------------------------
No canine gastric carcinoma measurement of drug exposure, bypass signalling, apoptotic
threshold, immune evasion or metabolic dependency was found. Five routes carry the literal
source ``no canine datum``. That is a large fraction of this universe, and it is the honest
state of the canine literature for a cancer studied mostly through pathology and pedigree
rather than therapeutics.

Limitations
-----------
The entire grounded evidence base is one breed in two countries, so the heritability, incidence
and subtype survivals are properties of the Belgian Shepherd Tervueren and Groenendael and
should not be transferred to gastric carcinoma in other breeds without a stated argument. The
endoscopy study is 27 dogs. No canine therapeutic series is anchored here at all: the survival
figures are from biopsy-classified cohorts, not from a treatment protocol, so this universe
describes a disease whose programme is largely undefined.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_GASTRIC", "canine_gastric_ledger"]

_HERITABILITY = "PMID:39852893"
_ENDOSCOPY = "PMID:33563310"
_SUBTYPE = "PMID:37174569"
_NO_CANINE_DATUM_GASTRIC = "no canine datum"

ESCAPE_UNIVERSE_GASTRIC: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "Drug exposure at the gastric mucosa",
        "Whatever systemic agent is given must reach the gastric wall. No canine gastric "
        "carcinoma exposure measurement exists.",
        "pharmacokinetic", _NO_CANINE_DATUM_GASTRIC),
    EscapeRoute(
        "L2", "Antigen-directed target escape",
        "Loss of a surface antigen an antigen-directed agent would depend on. No such agent is "
        "used in dogs with this disease.",
        "target", _SUBTYPE),
    EscapeRoute(
        "L3", "Proliferative signalling bypass",
        "Reactivation of growth signalling downstream of a targeted agent. No canine gastric "
        "carcinoma pathway measurement exists.",
        "bypass", _NO_CANINE_DATUM_GASTRIC),
    EscapeRoute(
        "L4", "Carcinoma apoptotic threshold",
        "Cells survive the apoptotic signal a cytotoxic would depend on. No canine gastric "
        "carcinoma measurement of this threshold exists.",
        "apoptosis", _NO_CANINE_DATUM_GASTRIC),
    EscapeRoute(
        "L5", "Diffuse-type disease progresses in weeks",
        "Diffuse-type (Laurén) and tubular-pattern (WHO) gastric carcinoma reach a median "
        "survival of 61 days -- about nine weeks from diagnosis. Any programme for this disease "
        "has that little time in half the cases.",
        "phenotypic", _SUBTYPE),
    EscapeRoute(
        "L6", "Transmural and serosal extension",
        "Diffuse-type carcinoma infiltrates the gastric wall rather than forming a resectable "
        "mass. No canine measurement of depth of invasion against outcome was found.",
        "sanctuary", _NO_CANINE_DATUM_GASTRIC),
    EscapeRoute(
        "L7", "Two diseases under one diagnosis",
        "Of 61 dogs with confirmed gastric carcinoma, 48% were diffuse and 52% intestinal by "
        "Laurén classification, with median survivals of 61 and 182 days: a three-fold "
        "difference decided at the biopsy, by a classification the clinical programme does not "
        "use.",
        "heterogeneity", _SUBTYPE),
    EscapeRoute(
        "L8", "Metaplasia-dysplasia field in the gastric mucosa",
        "Carcinoma was significantly associated with mucous metaplasia (P = 0.024) and glandular "
        "dysplasia (P = 0.006) -- but not with mucosal atrophy (P = 1) -- in endoscoped Belgian "
        "Shepherds. The mucosa surrounding the tumour is already altered, so removing one lesion "
        "leaves the field that produced it.",
        "microenvironment", _ENDOSCOPY),
    EscapeRoute(
        "L9", "Immune evasion in the gastric mucosa",
        "No tumour-directed immune effector is engaged. No canine gastric carcinoma measurement "
        "of immune evasion exists.",
        "immune", _NO_CANINE_DATUM_GASTRIC),
    EscapeRoute(
        "L10", "Metabolic dependency escape",
        "No metabolic dependency of canine gastric carcinoma is targeted, and none is measured in "
        "dogs.",
        "metabolic", _NO_CANINE_DATUM_GASTRIC),
    EscapeRoute(
        "L11", "Occult disease at the time it would be curable",
        "Gastric carcinoma was found in 6 of 27 endoscoped Belgian Shepherds, including 2 of 11 "
        "dogs with no clinical signs whatever, and the authors state that extensive endoscopic "
        "screening of asymptomatic dogs is unrealistic. The disease escapes by not being found, "
        "and the escape happens before any programme begins.",
        "detection", _ENDOSCOPY),
    EscapeRoute(
        "L12", "Breed-level recurrence through the germline",
        "Heritability 0.53 (SE 0.15) from 338 cases and 159 controls, ten-year cumulative "
        "incidence 4.7% (Tervueren) and 2.1% (Groenendael), and odds 5.0 (2.4-11.0) with an "
        "affected parent. Because diagnosis follows breeding age, curing every affected dog "
        "would leave the breed's incidence where it is. This route is closed by selection, not "
        "by therapy.",
        "germline", _HERITABILITY),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_GASTRIC}


def canine_gastric_ledger() -> ClosureLedger:
    """Escape closure of canine gastric/intestinal carcinoma. OPEN, and largely unmeasured."""
    closures = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: no antigen-directed agent is administered to dogs with this disease, so "
            "antigen loss cannot mediate escape from the programme",
            Claim("gastric-no-antigen-engaged",
                  "No antigen-directed agent is in canine use for gastric carcinoma, so antigen "
                  "loss has nothing to act on.",
                  Provenance(Grade.DERIVED, source=_SUBTYPE,
                             note="derivational closure: closed by what the programme does not "
                             "use, and weaker here than elsewhere because the programme itself is "
                             "barely defined in the canine literature. It reopens the moment an "
                             "antigen-directed arm is added.")),
        ),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none (nine weeks is shorter than most programmes take to act)",
            Claim("gastric-diffuse-survival",
                  "Median survival 61 days for diffuse-type and tubular-pattern gastric "
                  "carcinoma, against 182 days for intestinal and non-tubular types, in 61 dogs.",
                  Provenance(Grade.MEASURED, source=_SUBTYPE,
                             note="canine biopsy cohort, one breed; survival from diagnosis under "
                             "unstandardised management")),
            sites_open=("diffuse-subtype", "time-to-act")),
        RouteClosure(_U["L6"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L7"], ClosureStatus.OPEN,
            "none (the clinical programme does not act on the classification that predicts "
            "outcome)",
            Claim("gastric-two-diseases",
                  "61 dogs: 29 diffuse / 32 intestinal (Laurén) and 30 tubular / 31 other (WHO), "
                  "with median survival 61 vs 182 days on both splits.",
                  Provenance(Grade.MEASURED, source=_SUBTYPE,
                             note="two classification systems agreeing on the same three-fold "
                             "survival split in the same cohort")),
            sites_open=("subtype-not-acted-on", "diffuse-type-prognosis")),
        RouteClosure(
            _U["L8"], ClosureStatus.OPEN,
            "none (no field-directed arm; the altered mucosa is left in place)",
            Claim("gastric-field",
                  "Gastric carcinoma associated with mucous metaplasia (P = 0.024) and glandular "
                  "dysplasia (P = 0.006), not with mucosal atrophy (P = 1), in 27 endoscoped "
                  "Belgian Shepherds.",
                  Provenance(Grade.MEASURED, source=_ENDOSCOPY,
                             note="27 dogs; an association in endoscopic biopsies, not a "
                             "demonstrated progression sequence in an individual dog")),
            sites_open=("metaplastic-field", "dysplastic-field")),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"], ClosureStatus.OPEN,
            "none: endoscopic screening of asymptomatic dogs is the only closure available and "
            "the authors judge it unrealistic",
            Claim("gastric-occult",
                  "Gastric carcinoma in 6 of 27 endoscoped Belgian Shepherds, including 2 of 11 "
                  "with no clinical signs; vomiting carried an odds ratio of 9.9 (P = 0.016) only "
                  "where glandular dysplasia was present; serum C-reactive protein tended to rise "
                  "with more advanced disease (P = 0.063).",
                  Provenance(Grade.MEASURED, source=_ENDOSCOPY,
                             note="prospective canine endoscopy study, 27 dogs; the CRP trend did "
                             "not reach significance and is reported here as not usable")),
            sites_open=("asymptomatic-disease", "no-validated-biomarker")),
        RouteClosure(
            _U["L12"], ClosureStatus.OPEN,
            "none available to a therapeutic programme: the closure is breeding selection, and it "
            "requires genetic risk markers that do not yet exist for this breed",
            Claim("gastric-heritability",
                  "Heritability 0.53 (SE 0.15) from pedigree analysis of 338 cases and 159 "
                  "controls; ten-year cumulative incidence 4.7% (Tervueren) and 2.1% "
                  "(Groenendael); odds ratio 5.0 (95% CI 2.4-11.0) with an affected parent.",
                  Provenance(Grade.MEASURED, source=_HERITABILITY,
                             note="mixed-model pedigree estimate in one breed and one country; it "
                             "is a population-level quantity and does not predict any individual "
                             "dog's outcome")),
            sites_open=("late-onset-after-breeding-age", "no-genetic-risk-marker")),
    ]
    return ClosureLedger(
        "canine gastric / intestinal carcinoma (Belgian Shepherd Tervueren and Groenendael)",
        "surgical resection where resectable; no canine-validated medical protocol is established",
        tuple(closures),
    )
