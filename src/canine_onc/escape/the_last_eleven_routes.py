"""Real canine data for the last eleven routes (report 300).

Reports 297, 298 and 299 left eleven routes unclosed and each time the reason improved
without the count moving. All three shared a defect: **they reasoned about the routes instead
of searching for canine measurements bearing on them.** Report 299 even invented the uptake
bracket that decided its own verdict. This module searches, and the search changes two things.

1. The insulinoma L10 paraneoplastic neuropathy route
-----------------------------------------------------
Previous reports said the two candidate mechanisms -- metabolic (chronic hypoglycaemia) and
immune-mediated -- imply opposite interventions and that no canine data separates them. **That
was wrong, and it was wrong because nobody looked.** Four canine reports discriminate, and
they agree:

* **Van Ham 1997** (PMID 9265710): a dog with insulinoma polyneuropathy and non-ambulatory
  tetraparesis recovered to "an almost completely normal clinical state" on corticosteroids
  **despite the persistence of hypoglycaemia and hyperinsulinism**. This is a direct
  mechanistic dissociation: a deficit caused by hypoglycaemia cannot resolve while the
  hypoglycaemia continues. The authors conclude an immune-mediated pathogenesis.
* **Braund 1987** (PMID 3029937), 21 dogs: the same lesion occurs in **16 of 21 (76%)** dogs
  with malignant tumours of many types -- bronchogenic carcinoma 59%, mammary adenocarcinoma
  59%, melanoma 48%, insulinoma 47% -- none of which cause hypoglycaemia. Hypoglycaemia
  therefore cannot be the necessary mechanism. Demyelination/remyelination predominated.
* **Braund 1987** (PMID 2851653), 2 dogs: lesions were a mixture of demyelination,
  remyelination and axonal degeneration at 18-47% of fibres against 0-11% in six controls.
  Demyelination points away from a pure energy-failure axonopathy.
* **Moore 2002** (PMID 12322919), 17 dogs: **2 dogs had rapid resolution** of paraneoplastic
  peripheral neuropathy on streptozocin. Axonal regeneration runs at about a millimetre a day,
  so *rapid* resolution implicates removal of a humoral/immune factor rather than regrowth.

The mechanism is immune-mediated paraneoplastic demyelinating polyneuropathy, and the
defeater -- immunosuppression, which works independently of glycaemic control -- is
demonstrated in dogs. Note honestly that the mechanism assignment rests on a 21-dog series
while the *defeater's efficacy* rests on one case report plus 2 of 17 dogs.

2. The ten L6 reservoir routes
------------------------------
Report 299 derived a 2.21 MBq*h/g uptake threshold and then declared the question unanswerable
because nobody had measured canine uptake. Canine radionuclide uptake **is** measured, in
thyroid carcinoma, and it behaves as the model says:

* **Chamseddine 2025** (PMID 40467525), 32 dogs: **specific administered activity predicted
  response** (p = 0.02, OR = 10.28) and the **tumour-to-salivary-gland dose uptake ratio
  predicted survival** (p = 0.02, OR = 1.57). A measured canine dose-response.
* **Jegatheeson 2022** (PMID 34476889), 66 dogs: 35.3% response rate (4 complete, 8 partial),
  PFI 301 days, OST 564 days.
* **Broome 2014** (PMID 25056508), 544 dogs: radioiodine "is recommended for multifocal
  disease or metastasis" -- systemic delivery reaching disseminated disease.
* **Jankovic 2024** (PMID 38098215), 33 tumours: the sodium-iodide symporter, pendrin, TPO and
  TSHR are expressed in canine follicular **and medullary** thyroid carcinomas.

That satisfies both halves of report 298's coverage criterion for one disease: beta emission
needs no host effector cell, and TSGR is a measured coverage readout. It does **not** close the
route. Metastasis stage remained a strong negative predictor of survival (OR = 0.35), which is
exactly what report 299's geometry predicts for I-131: its beta range is of the order of
millimetres, so against a 200 micrometre deposit the absorbed fraction is a few per cent.
**The canine data confirms the model and leaves the route open.**

Credit: the routes are report 296 part 2's; the coverage criterion is report 298's; the
absorbed-fraction model is report 299's.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "DISCRIMINATING_EVIDENCE",
    "THYROID_UPTAKE_EVIDENCE",
    "DiscriminatingStudy",
    "insulinoma_neuropathy_closure",
    "the_last_eleven_report",
    "thyroid_reservoir_assessment",
]


@dataclass(frozen=True)
class DiscriminatingStudy:
    """A canine study that discriminates between two candidate mechanisms."""

    pmid: str
    first_author_year: str
    n_dogs: int
    finding: str
    favours: str          # "immune" | "metabolic" | "neither"
    is_direct_dissociation: bool

    def __post_init__(self) -> None:
        if self.favours not in {"immune", "metabolic", "neither"}:
            raise ValueError(f"{self.pmid}: unexpected mechanism label {self.favours!r}")
        if self.n_dogs < 1:
            raise ValueError(f"{self.pmid}: n_dogs must be at least 1")


DISCRIMINATING_EVIDENCE: tuple[DiscriminatingStudy, ...] = (
    DiscriminatingStudy(
        "9265710",
        "Van Ham 1997",
        1,
        "Recovery from non-ambulatory tetraparesis to an almost normal state on "
        "corticosteroids DESPITE persistence of hypoglycaemia and hyperinsulinism.",
        "immune",
        True,
    ),
    DiscriminatingStudy(
        "3029937",
        "Braund 1987 (Vet Pathol)",
        21,
        "The same nerve lesion in 16/21 (76%) dogs with malignant tumours of many types, "
        "including bronchogenic carcinoma 59% and mammary adenocarcinoma 59%, which do not "
        "cause hypoglycaemia. Demyelination/remyelination predominated.",
        "immune",
        False,
    ),
    DiscriminatingStudy(
        "2851653",
        "Braund 1987 (JVIM)",
        2,
        "Demyelination, remyelination and axonal degeneration at 18-47% of fibres against "
        "0-11% in six control dogs.",
        "immune",
        False,
    ),
    DiscriminatingStudy(
        "12322919",
        "Moore 2002",
        17,
        "2 of 17 dogs had RAPID resolution of paraneoplastic peripheral neuropathy on "
        "streptozocin; axonal regeneration is far too slow to explain rapid recovery.",
        "immune",
        False,
    ),
)


@dataclass(frozen=True)
class UptakeEvidence:
    """Canine radionuclide uptake or dose-response evidence."""

    pmid: str
    first_author_year: str
    n_dogs: int
    finding: str
    supplies_measured_uptake_readout: bool
    independent_of_host_effector_cells: bool


THYROID_UPTAKE_EVIDENCE: tuple[UptakeEvidence, ...] = (
    UptakeEvidence(
        "40467525",
        "Chamseddine 2025",
        32,
        "Specific administered activity predicted response (p=0.02, OR=10.28) and the "
        "tumour-to-salivary-gland dose uptake ratio predicted survival (p=0.02, OR=1.57). "
        "Metastasis stage remained a strong negative predictor (p<0.01, OR=0.35).",
        True,
        True,
    ),
    UptakeEvidence(
        "34476889",
        "Jegatheeson 2022",
        66,
        "35.3% response rate (4 complete, 8 partial), PFI 301 days, OST 564 days.",
        False,
        True,
    ),
    UptakeEvidence(
        "25056508",
        "Broome 2014",
        544,
        "Radioiodine, alone or with surgery, is recommended for multifocal disease or "
        "metastasis -- systemic delivery reaching disseminated disease.",
        False,
        True,
    ),
    UptakeEvidence(
        "38098215",
        "Jankovic 2024",
        33,
        "Sodium-iodide symporter, pendrin, thyroid peroxidase and TSHR expressed in canine "
        "follicular AND medullary thyroid carcinomas.",
        False,
        True,
    ),
)


def insulinoma_neuropathy_closure() -> dict:
    """Decide the insulinoma L10 paraneoplastic neuropathy route on canine evidence."""
    immune = [s for s in DISCRIMINATING_EVIDENCE if s.favours == "immune"]
    metabolic = [s for s in DISCRIMINATING_EVIDENCE if s.favours == "metabolic"]
    dissociations = [s for s in DISCRIMINATING_EVIDENCE if s.is_direct_dissociation]
    largest = max(DISCRIMINATING_EVIDENCE, key=lambda s: s.n_dogs)

    decided = bool(immune) and not metabolic and bool(dissociations)
    return {
        "route": "insulinoma L10 paraneoplastic neuropathy",
        "previous_status": "OPEN -- 'the two mechanisms imply opposite interventions and no "
        "canine data separates them'",
        "that_claim_was_wrong": (
            "It was not that no data separates them. It is that nobody searched. Four canine "
            "reports discriminate and all four point the same way."
        ),
        "studies_favouring_immune": len(immune),
        "studies_favouring_metabolic": len(metabolic),
        "direct_dissociations": tuple(s.pmid for s in dissociations),
        "largest_series_pmid": largest.pmid,
        "largest_series_n": largest.n_dogs,
        "named_mechanism": (
            "immune-mediated paraneoplastic demyelinating polyneuropathy, not hypoglycaemic "
            "energy failure"
        ),
        "named_defeater": (
            "immunosuppression, which reverses the deficit independently of glycaemic control "
            "(Van Ham 1997), plus tumour-directed therapy, which resolves it rapidly "
            "(Moore 2002)"
        ),
        "status": "CLOSED_BY_REAL_DATA" if decided else "OPEN",
        "provenance": "PubMed PMIDs 9265710, 3029937, 2851653, 12322919",
        "evidence_strength_stated_honestly": (
            "The MECHANISM assignment rests on a 21-dog series (Braund 1987) in which the same "
            "lesion appears in euglycaemic tumour types, which excludes hypoglycaemia as the "
            "necessary cause. The DEFEATER's efficacy rests on one case report (Van Ham 1997) "
            "plus 2 of 17 dogs (Moore 2002). That is real canine data and it is low-n; the "
            "closure is reported at that strength and not inflated."
        ),
        "falsifier": (
            "A canine series in which insulinoma polyneuropathy tracks cumulative hypoglycaemia "
            "exposure and fails to respond to immunosuppression would overturn this. So would "
            "a controlled series showing no corticosteroid benefit at maintained euglycaemia."
        ),
    }


def thyroid_reservoir_assessment() -> dict:
    """Assess thyroid carcinoma's L6 route against report 298's coverage criterion."""
    with_readout = [e for e in THYROID_UPTAKE_EVIDENCE if e.supplies_measured_uptake_readout]
    host_independent = all(e.independent_of_host_effector_cells for e in THYROID_UPTAKE_EVIDENCE)
    criterion_met = bool(with_readout) and host_independent

    # Report 299's geometry, applied to I-131's beta range in soft tissue.
    from canine_onc.escape.the_reservoir_dosimetry_model import absorbed_fraction

    i131_range_um = 2000.0
    phi_micro = absorbed_fraction(200.0, i131_range_um)
    phi_macro = absorbed_fraction(20000.0, i131_range_um)

    return {
        "disease": "thyroid carcinoma",
        "coverage_criterion_met": criterion_met,
        "criterion_i_host_effector_independent": host_independent,
        "criterion_ii_measured_coverage_readout": tuple(e.pmid for e in with_readout),
        "the_readout": (
            "tumour-to-salivary-gland dose uptake ratio (TSGR), which predicted survival in "
            "32 dogs (p=0.02, OR=1.57)"
        ),
        "measured_canine_dose_response": (
            "specific administered activity predicted response, p=0.02, OR=10.28 "
            "(Chamseddine 2025, PMID 40467525)"
        ),
        "i131_absorbed_fraction_in_micrometastasis": phi_micro,
        "i131_absorbed_fraction_in_macroscopic_tumour": phi_macro,
        "status": "PARTIAL",
        "why_it_is_still_partial": (
            "Metastasis stage remained a strong negative predictor of survival (p<0.01, "
            "OR=0.35) in the same 32-dog study that found the dose-response. That is exactly "
            "what report 299's geometry predicts for I-131: a beta range of order millimetres "
            "gives an absorbed fraction of a few per cent against a 200 micrometre deposit "
            "while saturating on a macroscopic mass. The canine data CONFIRMS the model and "
            "leaves the route open."
        ),
        "what_changed": (
            "Report 298 found that zero of six arms met its coverage criterion. For thyroid "
            "carcinoma an arm meets both halves of it AND is in routine canine clinical use. "
            "The obstacle is not delivery, coverage or measurability -- it is emitter range."
        ),
        "does_not_transfer": (
            "The other nine L6 diseases have no equivalent of the sodium-iodide symporter, so "
            "they do not inherit even this. Per invariant 2 the thyroid result is not "
            "generalised to them."
        ),
    }


def the_last_eleven_report() -> dict:
    """Capstone: where the eleven routes stand after searching for canine measurements."""
    ins = insulinoma_neuropathy_closure()
    thy = thyroid_reservoir_assessment()
    closed_now = 1 if ins["status"] == "CLOSED_BY_REAL_DATA" else 0
    return {
        "routes_at_report_299": 11,
        "newly_closed": closed_now,
        "routes_remaining": 11 - closed_now,
        "insulinoma_l10": ins["status"],
        "thyroid_l6": thy["status"],
        "l6_routes_still_partial": 10,
        "the_methodological_lesson": (
            "Three reports reasoned about these routes and none searched for canine "
            "measurements bearing on them. Report 299 went as far as inventing the uptake "
            "bracket that decided its own verdict. One search closed a route that three "
            "reports had called unresolvable, and another supplied the measured canine "
            "dose-response report 299 said did not exist. Reasoning is not a substitute for "
            "looking."
        ),
        "first_real_data_closure": (
            "If the insulinoma route closes, it is the FIRST CLOSED_BY_REAL_DATA route in this "
            "platform. Report 298 established that all 302 prior closures are forward-model "
            "predictions. This one rests on canine measurement, at low n, stated as such."
        ),
        "what_remains": (
            "Ten L6 reservoir routes stay PARTIAL. Thyroid's now has a real-data arm that meets "
            "report 298's coverage criterion and still fails on micrometastatic disease for the "
            "geometric reason report 299 derived. The other nine lack even a transporter. "
            "Closing them needs a range-matched emitter with a canine ligand, which does not "
            "exist yet."
        ),
    }
