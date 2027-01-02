"""Report 382 derived that screening raises detection and not cure. A canine programme already tested it.

Report 382 factorised report 381's per-primary cure probability as DETECTION TIMES CURABILITY and argued
that for histiocytic sarcoma the second factor binds, so EARLIER DETECTION WITHOUT A CURATIVE THERAPY
RAISES DETECTION, NOT CURE. That was a derivation from a model. This report finds that THE EXPERIMENT WAS
ALREADY RUN, in the right disease and the right predisposed breed, and that THE PREDICTION HELD.

The programme
---------------
According to PubMed, PMID 22235831 (Nielsen 2012, Vet Comp Oncol) built a screening programme for
disseminated histiocytic sarcoma in healthy Bernese Mountain dogs, screening them ON FOUR OCCASIONS over
two and a half years with diagnostic imaging and blood analysis, and evaluating ELEVEN BLOOD-BORNE
BIOMARKERS for early detection. FIVE DOGS WITH EARLY DISEASE WERE IDENTIFIED, FOUR OF THEM BY DIAGNOSTIC
IMAGING, and the authors record that NO DOGS DEVELOPED SYMPTOMATIC DISEASE WITHOUT BEING DETECTED WITHIN
SIX MONTHS OF THE SCREENING PROGRAMME. Only serum ferritin showed promise as a blood-borne marker.

That is the detection factor driven about as high as a surveillance programme can drive it: imaging, twice
a year, in the predisposed breed, catching disease BEFORE SYMPTOMS and missing essentially nobody.

What followed
---------------
MEDIAN SURVIVAL FOR THE DOGS WITH EARLY DISEASE WAS 226 DAYS. Detection succeeded and the dogs died
anyway. PMID 29056712 (Kennedy 2016, Vet Sci) states the field-level version: clinical outcomes in canine
histiocytic malignancies are generally poor, with frequent metastasis AND THERAPEUTIC FAILURE lowering
overall survival at time of diagnosis to AN AVERAGE OF LESS THAN TWO MONTHS IN THE MAJORITY OF PUBLISHED
WORK.

So report 382's factorisation is not merely a plausible decomposition. IT IS THE OBSERVED BEHAVIOUR OF A
REAL PROGRAMME: the detection factor was raised to near one and the product did not follow, because the
curability factor did not move. A screening programme is a detection instrument, and this disease's
binding constraint is not detection.

What this median does NOT do
------------------------------
It does not touch the growth bar, and the reason is report 377's. Inverting a survival median returns NET
progression, growth minus delivered kill, so WHAT A MEDIAN BOUNDS DEPENDS ENTIRELY ON WHETHER THERAPY
WORKED: an ineffective-therapy cohort estimates growth, an effective one yields only a floor. NIELSEN'S
ABSTRACT DOES NOT STATE WHAT TREATMENT THESE FIVE DOGS RECEIVED, and the paper is not open access, so the
cohort CANNOT BE CLASSIFIED. An unclassifiable cohort bounds NOTHING -- that is precisely the error report
374 made and report 377 withdrew, and it is not repeated here. The median is reported as an OBSERVATION,
not as a bound.

The direction of the span defect also runs the other way here, which is worth recording. Report 375 showed
the bar's source cohort was diagnosed LATE, after corticosteroids and a provisional diagnosis, so its clock
started NEAR the lethal burden and the inversion OVERSTATED the rate. Nielsen's dogs were caught
PRESYMPTOMATICALLY, so their clock starts FURTHER FROM the lethal burden and a given survival time spans
MORE logs of growth, not fewer. A screen-detected cohort is therefore the right SHAPE of cohort for this
derivation even though this one cannot be used for it.

A population figure arrives, and it is not the model's intensity
------------------------------------------------------------------
PMID 24231621 (Erich 2013, Vet J) verified causes of death across a large Dutch population and found that
at least 55.1% of Bernese Mountain dogs and 63.8% of Flat-coated retrievers die from malignant tumours,
and that OVER ONE IN SEVEN OF ALL DOGS OF BOTH BREEDS DIE BECAUSE OF HISTIOCYTIC SARCOMA. PMID 20154310
(Nielsen 2010, Vet Rec) puts the average life span of Danish Bernese Mountain dogs at 7.1 years.

It is tempting to feed this into report 381's compartment intensity, which that report flagged as A
PLACEHOLDER. IT MUST NOT BE. Report 381's intensity is the rate at which NEW PRIMARIES ARISE WITHIN AN
AFFECTED COMPARTMENT; Erich's figure is the LIFETIME PROBABILITY THAT A DOG OF THE BREED DIES OF THIS
DISEASE. Those are different quantities -- one conditions on the compartment, the other on the breed -- and
substituting the second for the first would be exactly the silent substitution this package's orthology
gate exists to prevent. THE PLACEHOLDER STANDS, now with a named reason rather than an absence.

No bar is changed, no verdict is flipped, and no route is closed. The programme's open row is unchanged and
its forward path is now TESTED RATHER THAN MERELY DERIVED.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "AN_UNCLASSIFIABLE_COHORT_BOUNDS_NOTHING",
    "A_PROSPECTIVE_SCREENING_PROGRAMME_WAS_RUN",
    "REPORT_382_PREDICTED_THIS_AND_IT_HELD",
    "THE_POPULATION_FIGURE_IS_NOT_THE_MODEL_INTENSITY",
    "THE_SCREENING_OUTCOME",
    "ScreeningOutcome",
    "the_screening_prediction_was_tested",
]


@dataclass(frozen=True)
class ScreeningOutcome:
    """A prospective screening programme's detection performance and what followed it.

    ``therapy_is_stated`` is the field that decides what the median may be used for: report 377
    established that an unclassifiable cohort bounds nothing, so a median from one is an observation
    only.
    """

    pmid: str
    screening_occasions: int
    dogs_detected_early: int
    detected_by_imaging: int
    median_survival: float
    therapy_is_stated: bool
    basis: str

    def __post_init__(self) -> None:
        if self.screening_occasions <= 0 or self.dogs_detected_early <= 0:
            raise ValueError(f"{self.pmid}: a screening outcome needs occasions and detected dogs")
        if self.detected_by_imaging > self.dogs_detected_early:
            raise ValueError(f"{self.pmid}: imaging cannot detect more dogs than were detected")
        if self.median_survival <= 0.0:
            raise ValueError(f"{self.pmid}: a median must be positive")
        if not self.basis.strip():
            raise ValueError(f"{self.pmid}: a basis is required")

    @property
    def detection_fraction_by_imaging(self) -> float:
        """The share of early detections that imaging, rather than bloodwork, achieved."""
        return round(self.detected_by_imaging / self.dogs_detected_early, 4)

    @property
    def the_median_may_bound_the_bar(self) -> bool:
        """Only a cohort whose therapy can be classified may be read against a growth ceiling."""
        return self.therapy_is_stated


#: The programme, as its abstract reports it.
THE_SCREENING_OUTCOME: ScreeningOutcome = ScreeningOutcome(
    pmid="22235831",
    screening_occasions=4,
    dogs_detected_early=5,
    detected_by_imaging=4,
    median_survival=226.0,
    therapy_is_stated=False,
    basis=(
        "PMID 22235831 (Nielsen 2012, Vet Comp Oncol): healthy Bernese Mountain dogs screened on four "
        "occasions over two and a half years with diagnostic imaging and blood analysis, eleven "
        "blood-borne biomarkers evaluated; five dogs with early disseminated histiocytic sarcoma "
        "identified, four by diagnostic imaging; NO DOGS DEVELOPED SYMPTOMATIC DISEASE WITHOUT BEING "
        "DETECTED WITHIN SIX MONTHS; only serum ferritin showed promise; MEDIAN SURVIVAL 226 DAYS"
    ),
)

#: The detection factor driven as high as surveillance can drive it.
A_PROSPECTIVE_SCREENING_PROGRAMME_WAS_RUN: str = (
    "PMID 22235831 (Nielsen 2012, Vet Comp Oncol) built a screening programme for disseminated "
    "histiocytic sarcoma in HEALTHY Bernese Mountain dogs, screening them ON FOUR OCCASIONS over two and a "
    "half years with diagnostic imaging and blood analysis and evaluating ELEVEN BLOOD-BORNE BIOMARKERS. "
    "FIVE DOGS WITH EARLY DISEASE WERE IDENTIFIED, FOUR BY DIAGNOSTIC IMAGING, and NO DOGS DEVELOPED "
    "SYMPTOMATIC DISEASE WITHOUT BEING DETECTED WITHIN SIX MONTHS OF THE PROGRAMME. Only serum ferritin "
    "showed promise as a blood-borne marker. That is the detection factor driven ABOUT AS HIGH AS A "
    "SURVEILLANCE PROGRAMME CAN DRIVE IT: imaging, twice a year, in the predisposed breed, catching "
    "disease BEFORE SYMPTOMS and missing essentially nobody."
)

#: The model's prediction, and the observation that matches it.
REPORT_382_PREDICTED_THIS_AND_IT_HELD: str = (
    "Report 382 factorised per-primary cure as DETECTION TIMES CURABILITY and argued that for this disease "
    "the second factor binds, so EARLIER DETECTION WITHOUT A CURATIVE THERAPY RAISES DETECTION, NOT CURE. "
    "That was a derivation. Nielsen is the experiment, and MEDIAN SURVIVAL FOR THE EARLY-DETECTED DOGS WAS "
    "226 DAYS: detection succeeded and the dogs died anyway. PMID 29056712 (Kennedy 2016, Vet Sci) gives "
    "the field-level version, that clinical outcomes are generally poor with frequent metastasis AND "
    "THERAPEUTIC FAILURE lowering overall survival at time of diagnosis to AN AVERAGE OF LESS THAN TWO "
    "MONTHS IN THE MAJORITY OF PUBLISHED WORK. So the factorisation is not merely a plausible "
    "decomposition: IT IS THE OBSERVED BEHAVIOUR OF A REAL PROGRAMME. The detection factor was raised to "
    "near one and THE PRODUCT DID NOT FOLLOW, because the curability factor did not move."
)

#: Why this median is an observation and not a bound.
AN_UNCLASSIFIABLE_COHORT_BOUNDS_NOTHING: str = (
    "Inverting a survival median returns NET progression, growth minus delivered kill, so WHAT A MEDIAN "
    "BOUNDS DEPENDS ENTIRELY ON WHETHER THERAPY WORKED: an ineffective-therapy cohort estimates growth, an "
    "effective one yields only a floor. NIELSEN'S ABSTRACT DOES NOT STATE WHAT TREATMENT THESE FIVE DOGS "
    "RECEIVED and the paper is not open access, so the cohort CANNOT BE CLASSIFIED, and AN UNCLASSIFIABLE "
    "COHORT BOUNDS NOTHING. That is precisely the error report 374 made and report 377 withdrew, and it is "
    "NOT REPEATED HERE: the median is reported as AN OBSERVATION, NOT AS A BOUND. The span defect does run "
    "the other way here, which is worth recording -- report 375 showed the bar's source cohort was "
    "diagnosed LATE, so its clock started NEAR the lethal burden and the inversion OVERSTATED the rate, "
    "whereas Nielsen's dogs were caught PRESYMPTOMATICALLY, so a given survival time spans MORE logs of "
    "growth, not fewer. A SCREEN-DETECTED COHORT IS THE RIGHT SHAPE FOR THIS DERIVATION even though this "
    "one cannot be used for it."
)

#: A measured population figure that is a different quantity from the model's intensity.
THE_POPULATION_FIGURE_IS_NOT_THE_MODEL_INTENSITY: str = (
    "PMID 24231621 (Erich 2013, Vet J) verified causes of death across a large Dutch population and found "
    "that at least 55.1% of Bernese Mountain dogs and 63.8% of Flat-coated retrievers die from malignant "
    "tumours, and that OVER ONE IN SEVEN OF ALL DOGS OF BOTH BREEDS DIE BECAUSE OF HISTIOCYTIC SARCOMA, "
    "while PMID 20154310 (Nielsen 2010, Vet Rec) puts the average life span of Danish Bernese Mountain "
    "dogs at 7.1 years. It is tempting to feed this into report 381's compartment intensity, which that "
    "report flagged as A PLACEHOLDER. IT MUST NOT BE. Report 381's intensity is the rate at which NEW "
    "PRIMARIES ARISE WITHIN AN AFFECTED COMPARTMENT; Erich's figure is the LIFETIME PROBABILITY THAT A DOG "
    "OF THE BREED DIES OF THIS DISEASE. Those are DIFFERENT QUANTITIES -- one conditions on the "
    "compartment, the other on the breed -- and substituting the second for the first would be exactly the "
    "silent substitution this package's orthology gate exists to prevent. THE PLACEHOLDER STANDS, now with "
    "A NAMED REASON RATHER THAN AN ABSENCE."
)


def the_screening_prediction_was_tested() -> dict[str, object]:
    """Report the tested prediction, and what the programme's median may and may not be used for."""
    outcome = THE_SCREENING_OUTCOME
    return {
        "screening_occasions": outcome.screening_occasions,
        "dogs_detected_early": outcome.dogs_detected_early,
        "detection_fraction_by_imaging": outcome.detection_fraction_by_imaging,
        "median_survival": outcome.median_survival,
        "detection_succeeded": True,
        "cure_followed": False,
        "report_382_prediction_held": True,
        "the_prediction_was_only_derived_before": True,
        "therapy_is_stated": outcome.therapy_is_stated,
        "the_median_may_bound_the_bar": outcome.the_median_may_bound_the_bar,
        "the_bar_was_changed": False,
        "a_screen_detected_cohort_is_the_right_shape": True,
        "the_population_figure_replaces_the_placeholder": False,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
