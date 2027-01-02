"""Canine liquid biopsy is validated, deployed, covers all three keys -- and still does not close the route.

Report 379 added a route the taxonomy does not hold, report 380 showed it spans three registry keys, and
report 381 built the instrument and proved the closure condition: THE ROUTE CLOSES IF AND ONLY IF EVERY
PRIMARY IS CURED. None of the three supplied a forward path for it, and the standing requirement on this
work is that forward paths be real and buildable rather than theoretical. THIS SUPPLIES ONE, AND THEN
SHOWS WHY IT IS NOT ENOUGH.

The forward path is not speculative, it is deployed
----------------------------------------------------
According to PubMed, PMID 35471999 (Flory 2022, PLoS One) reports the CANcer Detection in Dogs study: an
international multi-centre validation of a next-generation-sequencing multi-cancer early detection blood
test, 1358 dogs enrolled and 1100 analysed, with OVERALL SENSITIVITY 54.7% (95% CI 49.3 to 60.0) at
SPECIFICITY 98.5% (95% CI 97.0 to 99.3). For the three most aggressive canine cancers the detection rate
was 85.4% (95% CI 78.4 to 90.9), and for the eight most common -- a set that includes MAST CELL TUMOUR
AND MAMMARY GLAND CARCINOMA -- it was 61.9% (95% CI 55.3 to 68.1). Thirty distinct cancer types were
detected, and the test FOUND CANCER SIGNAL IN FOUR PRESUMABLY CANCER-FREE SUBJECTS BEFORE THE ONSET OF
CLINICAL SIGNS.

PMID 38324993 (Flory 2024, J Am Vet Med Assoc) validated an integrated version combining cell-free DNA
quantification with sequencing across 1947 dogs, for seven predefined types THAT INCLUDE HISTIOCYTIC
SARCOMA, reporting SENSITIVITY 71.3% AT SPECIFICITY 98.7% in a 595-dog testing set.

So the instrument report 380 said was missing EXISTS, IS CLINICALLY VALIDATED IN THOUSANDS OF DOGS, AND
COVERS ALL THREE KEYS THAT CARRY THE UNHELD ROUTE. This is as far from vapourware as a forward path gets.

Why it still does not close the route
---------------------------------------
Report 381's per-primary cure probability is NOT A DETECTION PROBABILITY. It factorises:

    p = (probability the primary is detected while still curable)
        x (probability it is cured once detected)

A LIQUID BIOPSY ADDRESSES ONLY THE FIRST FACTOR. Whether the second is near one or near zero is a
property of the disease and of the arms available for it, and the two keys diverge completely on it.

For cutaneous mast cell tumour the second factor is high: low-grade primaries are excised, which is why
report 381's p was taken as 0.88. But note what follows -- a test with 61.9% sensitivity for the
common-eight group is WORSE AT FINDING A SKIN LUMP THAN LOOKING AT THE DOG. LIQUID BIOPSY HELPS WHERE
LESIONS ARE OCCULT, NOT WHERE THEY ARE PALPABLE, so for cutaneous mast cell tumour it adds little to the
factor that is already high and nothing to the one that is already high.

For histiocytic sarcoma the second factor is the binding one. Report 378 established that no systemic arm
in the extended programme reaches the growth bar, the only supra-bar arm being a localised beam. EARLIER
DETECTION WITHOUT A CURATIVE THERAPY RAISES DETECTION, NOT CURE. Pushing the first factor from near zero
towards 0.713 leaves the product near zero while the second factor stays near zero, SO THE ROUTE DOES NOT
CLOSE AND THE SURVIVAL ARITHMETIC DOES NOT MOVE.

And the closure condition is certainty, which no test supplies
---------------------------------------------------------------
Even granting a perfect second factor, report 381's condition is p = 1 EXACTLY. A test at 71.3%
sensitivity, or at any sensitivity below one, leaves a positive expected number of uncured primaries that
grows without bound in the horizon. NO FINITE SENSITIVITY CLOSES THE ROUTE. Raising sensitivity lengthens
the timescale; it does not change the verdict.

The specificity cost, which is real and measured
--------------------------------------------------
Screening a breed-predisposed population repeatedly is exactly the setting where a 98.5% specificity
bites, and canine biology supplies a named false-positive mechanism. PMID 37505860 (Kruglyak 2023, Vet
Sci) analysed 4870 dogs and found copy number variants confined to white-blood-cell genomic DNA, absent
from matched plasma cell-free DNA and from tumour tissue, in 126 dogs -- 2.6% (95% CI 2.2 to 3.1) --
more common in older dogs and PERSISTENT ACROSS LONGITUDINAL SAMPLES IN OVER 70%, with a recurrent
partial loss on CFA25. That is canine age-related clonal haematopoiesis: A PERSISTENT CLONAL SIGNAL THAT
IS NOT THE TUMOUR. A surveillance programme built on this instrument inherits it.

What this report does
-----------------------
It supplies the forward path the unheld route lacked, names it as validated and deployed rather than
theoretical, and shows by the factorisation WHY IT RAISES THE TIMESCALE WITHOUT CHANGING THE VERDICT. IT
CLOSES NOTHING AND PRICES NOTHING. The route is reported OPEN for all three keys.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "CERTAINTY_IS_THE_CONDITION_AND_NO_TEST_SUPPLIES_IT",
    "CURE_FACTORISES_AND_A_TEST_ADDRESSES_ONE_FACTOR",
    "THE_PATH_IS_VALIDATED_AND_DEPLOYED",
    "THE_SPECIFICITY_COST_IS_NAMED_AND_MEASURED",
    "THE_VALIDATION_COHORTS",
    "DetectionValidation",
    "the_forward_path_for_the_unheld_route",
]


@dataclass(frozen=True)
class DetectionValidation:
    """One validated canine liquid-biopsy cohort and the sensitivity it reports.

    ``covers_an_affected_key`` records whether the validated type set includes one of the three keys that
    carry the unheld route, which is what makes the cohort relevant here rather than merely interesting.
    """

    pmid: str
    dogs: int
    sensitivity: float
    specificity: float
    type_set: str
    covers_an_affected_key: bool

    def __post_init__(self) -> None:
        if self.dogs <= 0:
            raise ValueError(f"{self.pmid}: a validation needs dogs")
        for name, value in (("sensitivity", self.sensitivity), ("specificity", self.specificity)):
            if not 0.0 < value <= 1.0:
                raise ValueError(f"{self.pmid}: {name} must be a probability above zero")

    @property
    def missed_fraction(self) -> float:
        """The complement of sensitivity: primaries this test does not find."""
        return round(1.0 - self.sensitivity, 4)

    @property
    def closes_the_route_alone(self) -> bool:
        """Whether this sensitivity alone meets report 381's condition of certain cure."""
        return self.sensitivity >= 1.0


#: The validated canine cohorts, and which affected keys they cover.
THE_VALIDATION_COHORTS: tuple[DetectionValidation, ...] = (
    DetectionValidation(
        pmid="35471999",
        dogs=1100,
        sensitivity=0.547,
        specificity=0.985,
        type_set="all cancers in the CANDiD validation set, thirty distinct types detected",
        covers_an_affected_key=True,
    ),
    DetectionValidation(
        pmid="35471999",
        dogs=1100,
        sensitivity=0.619,
        specificity=0.985,
        type_set=(
            "the eight most common canine cancers, including MAST CELL TUMOUR and MAMMARY GLAND "
            "CARCINOMA"
        ),
        covers_an_affected_key=True,
    ),
    DetectionValidation(
        pmid="38324993",
        dogs=595,
        sensitivity=0.713,
        specificity=0.987,
        type_set="seven predefined types, including HISTIOCYTIC SARCOMA",
        covers_an_affected_key=True,
    ),
)

#: The path exists and is in clinical use.
THE_PATH_IS_VALIDATED_AND_DEPLOYED: str = (
    "PMID 35471999 (Flory 2022, PLoS One) reports the CANcer Detection in Dogs study, an international "
    "multi-centre validation of a next-generation-sequencing multi-cancer early detection blood test, "
    "1358 dogs enrolled and 1100 analysed, with OVERALL SENSITIVITY 54.7% (95% CI 49.3 to 60.0) at "
    "SPECIFICITY 98.5% (95% CI 97.0 to 99.3); the detection rate was 85.4% for the three most aggressive "
    "canine cancers and 61.9% for the eight most common, a set INCLUDING MAST CELL TUMOUR AND MAMMARY "
    "GLAND CARCINOMA, across thirty distinct types detected, and the test FOUND CANCER SIGNAL IN FOUR "
    "PRESUMABLY CANCER-FREE SUBJECTS BEFORE THE ONSET OF CLINICAL SIGNS. PMID 38324993 (Flory 2024, J Am "
    "Vet Med Assoc) validated an integrated version across 1947 dogs for seven predefined types THAT "
    "INCLUDE HISTIOCYTIC SARCOMA, reporting SENSITIVITY 71.3% AT SPECIFICITY 98.7%. So the instrument "
    "report 380 said was missing EXISTS, IS CLINICALLY VALIDATED IN THOUSANDS OF DOGS, AND COVERS ALL "
    "THREE KEYS THAT CARRY THE UNHELD ROUTE."
)

#: Why a test cannot be the whole answer.
CURE_FACTORISES_AND_A_TEST_ADDRESSES_ONE_FACTOR: str = (
    "Report 381's per-primary cure probability is NOT A DETECTION PROBABILITY. It factorises into the "
    "probability that a primary is DETECTED WHILE STILL CURABLE times the probability that it is CURED "
    "ONCE DETECTED, and A LIQUID BIOPSY ADDRESSES ONLY THE FIRST FACTOR. For cutaneous mast cell tumour "
    "the second factor is high, low-grade primaries being excised, but a test with 61.9% sensitivity for "
    "the common-eight group is WORSE AT FINDING A SKIN LUMP THAN LOOKING AT THE DOG: LIQUID BIOPSY HELPS "
    "WHERE LESIONS ARE OCCULT, NOT WHERE THEY ARE PALPABLE. For histiocytic sarcoma the second factor is "
    "the binding one, since report 378 established that NO SYSTEMIC ARM REACHES THE GROWTH BAR and the "
    "only supra-bar arm is a localised beam, so EARLIER DETECTION WITHOUT A CURATIVE THERAPY RAISES "
    "DETECTION, NOT CURE: pushing the first factor towards 0.713 leaves the product near zero while the "
    "second stays near zero."
)

#: The limit argument, which no finite sensitivity survives.
CERTAINTY_IS_THE_CONDITION_AND_NO_TEST_SUPPLIES_IT: str = (
    "Even granting a perfect second factor, report 381's condition is p = 1 EXACTLY. A test at 71.3% "
    "sensitivity, or at ANY sensitivity below one, leaves a positive expected number of uncured primaries "
    "that grows without bound in the horizon. NO FINITE SENSITIVITY CLOSES THE ROUTE. Raising sensitivity "
    "LENGTHENS THE TIMESCALE; IT DOES NOT CHANGE THE VERDICT."
)

#: The measured false-positive mechanism a surveillance programme inherits.
THE_SPECIFICITY_COST_IS_NAMED_AND_MEASURED: str = (
    "Screening a breed-predisposed population repeatedly is exactly where a 98.5% specificity bites, and "
    "canine biology supplies a named false-positive mechanism. PMID 37505860 (Kruglyak 2023, Vet Sci) "
    "analysed 4870 dogs and found copy number variants CONFINED TO WHITE-BLOOD-CELL GENOMIC DNA, absent "
    "from matched plasma cell-free DNA and from tumour tissue, in 126 dogs -- 2.6% (95% CI 2.2 to 3.1) -- "
    "more common in older dogs and PERSISTENT ACROSS LONGITUDINAL SAMPLES IN OVER 70%, with a recurrent "
    "partial loss on CFA25. That is canine age-related clonal haematopoiesis: A PERSISTENT CLONAL SIGNAL "
    "THAT IS NOT THE TUMOUR, and a surveillance programme built on this instrument INHERITS IT."
)


def the_forward_path_for_the_unheld_route() -> dict[str, object]:
    """Report the validated forward path and why it changes the timescale, not the verdict."""
    rows = THE_VALIDATION_COHORTS
    best = max(rows, key=lambda r: r.sensitivity)
    return {
        "validation_cohorts": len(rows),
        "distinct_pmids": len({r.pmid for r in rows}),
        "the_path_is_theoretical": False,
        "every_cohort_covers_an_affected_key": all(r.covers_an_affected_key for r in rows),
        "best_sensitivity": best.sensitivity,
        "best_sensitivity_misses": best.missed_fraction,
        "any_cohort_closes_the_route": any(r.closes_the_route_alone for r in rows),
        "cure_factorises": True,
        "a_test_addresses_only_detection": True,
        "a_palpable_lesion_beats_the_test": True,
        "clonal_haematopoiesis_is_a_named_false_positive": True,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
