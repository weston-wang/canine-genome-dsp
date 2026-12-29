"""Canine intracranial neoplasia: a hand-built escape universe.

Report 475. **Twelve routes on twelve axes**, with ``detection`` (the diagnosis is usually
radiological, not histological), ``iatrogenic`` (the brain is the organ at risk) and
``endpoint`` -- a route that exists because in this disease **shrinking the tumour and
restoring the dog are measurably different things**.

This universe is the best-evidenced in the package: one of its anchors is a **randomised
controlled trial in dogs**, and another draws on two randomised trials.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **More dose did not help, and it was tested properly.** Staudinger et al. 2022, J Vet Intern
  Med, PMID 35775129: a **randomised controlled trial** in 57 dogs with primary intracranial
  neoplasia, 28 on 10 x 4 Gy and 29 on the same with an 11% physical dose increase to the
  macroscopic tumour volume (simultaneous integrated boost, +4.45 Gy). **The dose escalation
  did not improve outcome.** Overall time to progression 708 days (control 828, boost 627,
  P = .07); median overall survival 684 days (control 724, boost 557, P = .47). Mild transient
  adverse effects in 5 dogs and **no severe late effects**. **None of the tested variables was
  prognostic.**
* **Tumour shrinkage and neurological function come apart.** Ruessli et al. 2026, J Vet Intern
  Med, PMID 42043980: 106 dogs on 10-fraction definitive radiotherapy, drawn from two
  randomised trials, with prospective validated neurodisability scoring. Diagnoses were
  extraparenchymal 45.3%, intraparenchymal 35.8%, pituitary 18.9%; median follow-up 581 days.
  Median tumour shrinkage at six months was **-39% (extraparenchymal), -83%
  (intraparenchymal) and -47% (pituitary)**, all significant; at peak response **76% of dogs
  had no or only mild neurological deficits**. But the correlation between tumour reduction
  and neurodisability score was **moderate and present only at six months (r = 0.395,
  P = .002)**, and the authors conclude that neurological function did not always track
  volume. Notably the score **improved significantly before radiotherapy began (P = .04),
  because of medical management**.
* **The diagnosis is usually an image.** Van Asselt et al. 2020, Vet Radiol Ultrasound, PMID
  32356907: 52 dogs given definitive intensity-modulated radiotherapy at four facilities, 45-50
  Gy in 18-20 fractions. **Presumed radiological diagnoses** were 37 meningiomas, 12 gliomas
  and one peripheral nerve sheath tumour -- diagnosed by MRI, not histology. Median survival
  18.1 months (95% CI 12.3-26.6). Increasing severity of neurological signs at diagnosis
  predicted worse outcome. The authors note that increasing conformity **calls for accurate
  target delineation and daily positioning to decrease the risk of a geographic miss**.
* **Glioma responds about as well as meningioma.** Magalhães et al. 2021, In Vivo, PMID
  33622909: 32 dogs treated with radiotherapy alone, median survival 524 days overall, 512 for
  glioma and 536 for meningioma, with **no significant difference between definitive and
  palliative protocols (P = 0.130)** and no prognostic factor identified -- which the authors
  read as reason to revise the perception that glial tumours respond poorly.

What is honestly OPEN and uncited
---------------------------------
No canine intracranial measurement of bypass signalling, apoptotic threshold, stromal
dependency, immune evasion or metabolic dependency was found: five routes carry the literal
source ``no canine datum``.

Limitations
-----------
Because most diagnoses are radiological, the subtype-specific numbers above describe
**imaging categories, not verified histologies**, and any route reasoning from subtype
inherits that. PMID 42043980 and PMID 35775129 come from the same institution and overlapping
trials, so they are not independent. The blood-brain barrier is not treated as a route here:
the programme is radiotherapy, which does not cross it -- the barrier belongs to a drug arm
this disease does not have in dogs.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_CNS", "canine_cns_ledger"]

_RCT = "PMID:35775129"
_FUNCTION = "PMID:42043980"
_IMRT = "PMID:32356907"
_GLIOMA = "PMID:33622909"
_NO_CANINE_DATUM_CNS = "no canine datum"

ESCAPE_UNIVERSE_CNS: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "Geographic miss of a conformal plan",
        "Highly conformal delivery concentrates dose on a delineated volume, so accuracy of "
        "target delineation and daily positioning becomes the delivery variable: the authors of "
        "the canine IMRT series name geographic miss as the risk conformity creates.",
        "pharmacokinetic", _IMRT),
    EscapeRoute(
        "L2", "Antigen-directed target escape",
        "Loss of a surface antigen an antigen-directed agent would depend on. No such agent is "
        "used in the canine standard programme for intracranial tumours.",
        "target", _RCT),
    EscapeRoute(
        "L3", "Proliferative signalling bypass",
        "Reactivation of growth signalling downstream of a targeted agent. No canine "
        "intracranial pathway measurement exists.",
        "bypass", _NO_CANINE_DATUM_CNS),
    EscapeRoute(
        "L4", "Radioresistance that more dose does not overcome",
        "Cells survive the dose delivered. A randomised trial raised the physical dose by 11% "
        "to the macroscopic tumour volume and **outcome did not improve** -- time to "
        "progression 828 vs 627 days and overall survival 724 vs 557 days, neither "
        "significant. Escalation is not the lever.",
        "apoptosis", _RCT),
    EscapeRoute(
        "L5", "Progression after response",
        "Time to progression of 708 days overall and median survival 684 days: the disease is "
        "controlled and then progresses.",
        "phenotypic", _RCT),
    EscapeRoute(
        "L6", "Intraparenchymal location among organs at risk",
        "The tumour sits inside the organ the plan must spare. Intraparenchymal tumours made up "
        "35.8% of 106 dogs and shrank most (-83% at six months), yet the brain around them "
        "bounds how much dose can be delivered.",
        "sanctuary", _FUNCTION),
    EscapeRoute(
        "L7", "Glioma, meningioma and pituitary tumour under one protocol",
        "Extraparenchymal, intraparenchymal and pituitary tumours shrink by -39%, -83% and -47% "
        "at six months under the same prescription, while glioma and meningioma reach similar "
        "survival (512 vs 536 days) and definitive and palliative protocols are "
        "indistinguishable (P = 0.130). The protocol does not discriminate and, on these data, "
        "largely need not.",
        "heterogeneity", _FUNCTION + "+" + _GLIOMA),
    EscapeRoute(
        "L8", "Peritumoural oedema and stromal support",
        "Oedema and the peritumoural environment contribute to the clinical picture. No canine "
        "measurement of stromal dependency in intracranial tumours exists.",
        "microenvironment", _NO_CANINE_DATUM_CNS),
    EscapeRoute(
        "L9", "Immune evasion in the CNS",
        "No tumour-directed immune effector is engaged by radiotherapy. No canine intracranial "
        "measurement of immune evasion exists.",
        "immune", _NO_CANINE_DATUM_CNS),
    EscapeRoute(
        "L10", "Metabolic dependency escape",
        "No metabolic dependency of canine intracranial tumours is targeted, and none is "
        "measured in dogs.",
        "metabolic", _NO_CANINE_DATUM_CNS),
    EscapeRoute(
        "L11", "The tumour is identified by an image, not a biopsy",
        "In the canine IMRT series all 52 dogs carried **presumed radiological diagnoses** from "
        "MRI -- 37 meningiomas, 12 gliomas, one nerve sheath tumour -- and across the 106-dog "
        "cohort diagnoses are likewise imaging-based. A programme aimed at a tumour nobody has "
        "typed can be aimed at the wrong tumour, and every subtype number here inherits that.",
        "detection", _IMRT + "+" + _FUNCTION),
    EscapeRoute(
        "L12", "Shrinking the tumour is not restoring the dog",
        "Tumour volume fell significantly at six and twelve months, and 76% of dogs reached no "
        "or only mild deficits -- but the correlation between the two was only moderate and "
        "only at six months (r = 0.395, P = .002), and neurodisability improved significantly "
        "**before radiotherapy started**, on medical management alone (P = .04). The endpoint "
        "the programme optimises is not the endpoint that matters, and in dogs the two have "
        "been measured apart.",
        "endpoint", _FUNCTION),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_CNS}


def canine_cns_ledger() -> ClosureLedger:
    """Escape closure of canine intracranial neoplasia under definitive radiotherapy. OPEN."""
    closures = [
        RouteClosure(
            _U["L1"], ClosureStatus.PARTIAL,
            "image-guided positioning and conformal planning deliver the prescribed dose and "
            "were well tolerated; the delineation on which they depend is itself the residual "
            "risk",
            Claim("cns-geographic-miss",
                  "52 dogs given 45-50 Gy definitive IMRT at four facilities reached a median "
                  "survival of 18.1 months (95% CI 12.3-26.6) with few acute, acute-delayed or "
                  "late effects; the authors identify accurate delineation and daily "
                  "positioning as what conformity requires to avoid geographic miss.",
                  Provenance(Grade.MEASURED, source=_IMRT,
                             note="multi-institutional canine retrospective; geographic miss is "
                             "named as a mechanism, not measured as a rate")),
            sites_open=("target-delineation", "daily-positioning")),
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: definitive radiotherapy depends on no surface antigen, so antigen loss "
            "cannot mediate escape from this programme",
            Claim("cns-no-antigen-engaged",
                  "No antigen-directed agent is administered, so antigen loss has nothing to "
                  "act on.",
                  Provenance(Grade.DERIVED, source=_RCT,
                             note="derivational closure: closed by what the programme does not "
                             "use. It reopens the moment an antigen-directed arm is added.")),
        ),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L4"], ClosureStatus.OPEN,
            "none: an 11% dose increase was tested in a randomised trial and did not improve "
            "outcome",
            Claim("cns-dose-escalation-null",
                  "Randomised controlled trial, 57 dogs: 10 x 4 Gy versus the same with a 4.45 "
                  "Gy simultaneous integrated boost. Time to progression 828 vs 627 days "
                  "(P = .07) and median overall survival 724 vs 557 days (P = .47); the dose "
                  "escalation did not result in better outcome and no variable was prognostic.",
                  Provenance(Grade.MEASURED, source=_RCT,
                             note="a RANDOMISED canine trial -- the strongest evidence class in "
                             "this package -- and its result is a null, with the boost arm "
                             "numerically worse")),
            sites_open=("radioresistant-disease", "escalation-is-not-the-lever")),
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none (progression follows control at a median of about two years)",
            Claim("cns-progression",
                  "Overall time to progression 708 days (95% CI 545-872) and median overall "
                  "survival 684 days (95% CI 516-853) across both randomised arms.",
                  Provenance(Grade.MEASURED, source=_RCT,
                             note="intention-to-treat analysis of the randomised trial")),
            sites_open=("local-progression",)),
        RouteClosure(
            _U["L6"], ClosureStatus.PARTIAL,
            "intraparenchymal tumours shrank most of all (-83% at six months) and severe late "
            "adverse effects were not seen; the dose that can be given is still bounded by the "
            "brain",
            Claim("cns-intraparenchymal",
                  "Intraparenchymal tumours were 35.8% of 106 dogs and showed median shrinkage "
                  "of -83% at six months; in the randomised trial mild transient adverse effects "
                  "occurred in 5 dogs and severe late effects were not seen.",
                  Provenance(Grade.MEASURED, source=_FUNCTION + "+" + _RCT,
                             note="the organ-at-risk constraint is real but was not the binding "
                             "limit in these cohorts, which is why this is PARTIAL rather than "
                             "OPEN")),
            sites_open=("organ-at-risk-dose-limit", "radiation-necrosis-risk")),
        RouteClosure(
            _U["L7"], ClosureStatus.OPEN,
            "none, and on these data little is needed: subtypes reach similar survival under one "
            "protocol",
            Claim("cns-subtype",
                  "Median survival 524 days overall, 512 for glioma and 536 for meningioma, with "
                  "no significant difference between definitive and palliative protocols "
                  "(P = 0.130); six-month shrinkage -39% / -83% / -47% by compartment.",
                  Provenance(Grade.MEASURED, source=_GLIOMA + "+" + _FUNCTION,
                             note="32 dogs and 106 dogs; the glioma/meningioma equivalence is "
                             "the authors' stated reason to revise the view that glial tumours "
                             "respond poorly")),
            sites_open=("subtype-specific-protocols-absent",)),
        RouteClosure(_U["L8"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"], ClosureStatus.OPEN,
            "none: histological confirmation is not routinely obtained before irradiating a "
            "canine brain tumour",
            Claim("cns-radiological-diagnosis",
                  "All 52 dogs in the IMRT series carried presumed radiological diagnoses from "
                  "MRI (37 meningiomas, 12 gliomas, one nerve sheath tumour); the 106-dog "
                  "functional cohort is described as imaging-based intracranial neoplasia.",
                  Provenance(Grade.MEASURED, source=_IMRT + "+" + _FUNCTION,
                             note="this is a documented property of canine neuro-oncology "
                             "practice and it limits every subtype claim in this universe")),
            sites_open=("unverified-histology", "subtype-misassignment")),
        RouteClosure(
            _U["L12"], ClosureStatus.OPEN,
            "none: the programme is steered by volume and the dog is judged by function, and the "
            "two were measured to correlate only moderately",
            Claim("cns-volume-versus-function",
                  "Tumour volume decreased significantly at 6 and 12 months and 76% of dogs "
                  "reached no or mild deficits at peak response, but tumour reduction correlated "
                  "with neurodisability only at six months and only moderately (r = 0.395, "
                  "P = .002); neurodisability also improved significantly before radiotherapy "
                  "on medical management alone (median 1.0, P = .04).",
                  Provenance(Grade.MEASURED, source=_FUNCTION,
                             note="106 dogs with prospective validated neurodisability scoring "
                             "from two randomised trials; the pre-radiotherapy improvement means "
                             "part of the functional benefit attributed to radiotherapy belongs "
                             "to corticosteroids")),
            sites_open=("function-not-tracked-by-volume", "steroid-attributable-improvement")),
    ]
    return ClosureLedger(
        "canine intracranial neoplasia (meningioma, glioma and pituitary tumour)",
        "definitive-intent fractionated or intensity-modulated radiotherapy, with "
        "corticosteroid medical management",
        tuple(closures),
    )
