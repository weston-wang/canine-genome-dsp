"""Two UK dogs progressed to death, and they damage two claims this package made last.

Report 365 predicted that CTVT chemoresistance is M-PHASE KINETIC, and named its own falsifier: a
cycle-phase-nonspecific agent failing to rescue a resistant case. Report 363 named the progressing
population as PUPPIES AND IMMUNOSUPPRESSED DOGS. One open-access case report, read in full the day
after both claims were committed, damages each of them.

It is recorded here because AGENTS.md makes negative results first-class, and because a prediction
that is only ever checked against the data that suggested it is not a prediction.

The series
----------
PMID 36990106 (Hall 2023, J Small Anim Pract, PMC7615759) reports CTVT transmitted between two dogs
inside the United Kingdom, both imported from endemic regions, and follows both to euthanasia with
dates. Diagnosis in both was confirmed by cytology, histology, immunohistochemistry (vimentin
positive; CD3, CD79a, CD18 and Iba1 negative) and PCR for the LINE-MYC rearrangement.

  - Case 1, a 5-year-old entire bitch imported from Romania in January 2019 having already failed
    vincristine and doxorubicin abroad: ten weekly vincristine doses to April 2019 gave a marked
    reduction with RESIDUAL DISEASE AND NO FURTHER RESPONSE over the last three; CT in April 2019
    showed pulmonary nodules read as metastases; six doxorubicin doses at 14-day intervals gave an
    initial partial response then LOCAL PROGRESSION; single doses in December 2019 and July 2020
    produced NO CLINICAL RESPONSE; euthanasia April 2021 on progression of the primary tumour with
    respiratory deterioration.
  - Case 2, an 8-month-old NEUTERED male imported from Cyprus, which acquired genital CTVT from Case 1
    despite castration, 22 months after Case 1 entered the household: five weekly vincristine doses
    left a bulky 4.9 x 3 cm mass; two doxorubicin doses gave NO MEASURABLE RESPONSE; 20 Gy in five
    fractions gave a partial response, after which a cavitating neck metastasis appeared within a
    month and PCR-confirmed CTVT filled every liver lobe; euthanasia followed rapid deterioration.

Two dogs are not a median, and this is not offered as one.

What it does to report 365's prediction
----------------------------------------
Report 365 argued that resistance tracks proliferative kinetics, so agents that do not require mitosis
should rescue it, and offered as falsifier a cycle-nonspecific agent failing on a resistant case.
DOXORUBICIN INTERCALATES AND IS CYCLE-PHASE-NONSPECIFIC, AND IT FAILED IN BOTH DOGS -- a transient
partial response then progression in Case 1, no measurable response at all in Case 2. Radiotherapy,
also cycle-independent, achieved only a partial response before new metastasis.

This is not a clean falsification, and saying so is not a rescue of the hypothesis: THE PREDICTOR WAS
NEVER MEASURED IN THESE DOGS. No mitotic count, anisokaryosis grade or binucleation status is
reported, so these cases were not cytologically predicted resistant in the sense PMID 40159428
defines. What they establish is that the kinetic account is INSUFFICIENT ALONE, because resistance
here survived three mechanistically distinct modalities.

The paper names the alternative directly: resistance "may be conferred by alteration in tumour genetic
or epigenetic state OR BY FAILURE OF THE HOST IMMUNE SYSTEM TO EXECUTE CHEMOTHERAPY-TRIGGERED
IMMUNE-MEDIATED TUMOUR REGRESSION". If vincristine's effect in CTVT is partly immune-mediated rather
than purely cytotoxic, then a low mitotic count may be a marker of a tumour state that also resists
immune clearance, and report 365's reading of the cytology score is one of at least two live
mechanisms rather than the mechanism.

What it does to report 363's population claim
----------------------------------------------
Report 363 named the progressing population as puppies and immunosuppressed dogs, following PMID
14535580. THESE TWO DOGS WERE NEITHER. The authors state that there is no reason to believe either
was immune deficient -- unrelated animals in a domestic setting with good veterinary access, unlike
free-ranging street dogs -- and conclude that treatment failure was likely TUMOUR-INTRINSIC. The
earlier claim was too narrow and is widened here rather than withdrawn: host immunosuppression is one
route to progression, and a tumour-intrinsic resistant lineage is another.

The lineage hypothesis, which only a transmissible cancer permits
-----------------------------------------------------------------
The authors raise a possibility with no analogue in a host-derived tumour: that chemoresistance and
metastatic potential were ACQUIRED BY CASE 1 UNDER PARTIAL TREATMENT AND THEN PHYSICALLY TRANSMITTED
TO CASE 2 as living cells. In a clonally transmissible cancer, a resistant subclone selected in one
host can become the inoculum for the next. The note in the series that Case 2 was infected DESPITE
CASTRATION, at the base of the penis, indicating transmission during vaginal penetration, matters for
the same reason: neutering does not interrupt it.

That is a testable proposition -- sequence paired tumours from a transmission pair and ask whether
resistance-associated variants in the recipient were present in the donor after treatment -- and it is
recorded as untested.

CTVT's row stays OPEN. Twenty-one of twenty-two.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "A_CYCLE_NONSPECIFIC_AGENT_FAILED_IN_BOTH",
    "THE_LINEAGE_HYPOTHESIS_IS_UNTESTED",
    "THE_PROGRESSING_POPULATION_IS_WIDER_THAN_REPORT_363_SAID",
    "THE_TRANSMISSION_PAIR",
    "WHY_THIS_IS_NOT_A_CLEAN_FALSIFICATION",
    "ProgressionCase",
    "the_prediction_took_a_hit",
]


@dataclass(frozen=True)
class ProgressionCase:
    """One dog followed to progression, with the modalities it failed named in order.

    A case is admissible as evidence against a rescue prediction only if the agents are recorded with
    their cycle dependence, since that is the property the prediction turns on.
    """

    case: str
    signalment: str
    modalities_failed: tuple[tuple[str, str, str], ...]
    outcome: str
    predictor_measured: bool

    def __post_init__(self) -> None:
        if not self.modalities_failed:
            raise ValueError("name the modalities, or this is not a progression case")
        for agent, dependence, result in self.modalities_failed:
            if dependence not in {"cycle-specific", "cycle-nonspecific"}:
                raise ValueError(f"{agent}: cycle dependence must be stated explicitly")
            if not result.strip():
                raise ValueError(f"{agent}: the observed result must be recorded")

    @property
    def cycle_nonspecific_failures(self) -> tuple[str, ...]:
        """The agents whose failure here bears on report 365's rescue prediction."""
        return tuple(a for a, d, _ in self.modalities_failed if d == "cycle-nonspecific")


#: The two dogs, followed to euthanasia. Not a median and not offered as one.
THE_TRANSMISSION_PAIR: tuple[ProgressionCase, ...] = (
    ProgressionCase(
        case="case 1 (PMID 36990106)",
        signalment=(
            "5-year-old entire crossbred bitch imported from Romania January 2019, having already "
            "failed vincristine and doxorubicin abroad"
        ),
        modalities_failed=(
            (
                "vincristine, ten weekly doses",
                "cycle-specific",
                "marked reduction then residual disease with no further response over the last three",
            ),
            (
                "doxorubicin, six doses at 14-day intervals",
                "cycle-nonspecific",
                "initial partial response then local progression",
            ),
            (
                "single salvage doses December 2019 and July 2020",
                "cycle-nonspecific",
                "no clinical response",
            ),
        ),
        outcome=(
            "pulmonary nodules read as metastases on CT April 2019; euthanasia April 2021 on "
            "progression of the primary tumour with respiratory deterioration"
        ),
        predictor_measured=False,
    ),
    ProgressionCase(
        case="case 2 (PMID 36990106)",
        signalment=(
            "8-month-old NEUTERED male imported from Cyprus, infected by case 1 at the base of the "
            "penis despite castration, 22 months after case 1 entered the household"
        ),
        modalities_failed=(
            (
                "vincristine, five weekly doses",
                "cycle-specific",
                "modest reduction leaving a bulky 4.9 x 3 cm mass",
            ),
            (
                "doxorubicin, two doses at three-week intervals",
                "cycle-nonspecific",
                "no measurable response",
            ),
            (
                "radiotherapy, 20 Gy in five fractions",
                "cycle-nonspecific",
                "partial response, then a cavitating neck metastasis within a month",
            ),
        ),
        outcome=(
            "PCR-confirmed CTVT in every liver lobe and in mandibular lymph nodes; euthanasia after "
            "rapid deterioration"
        ),
        predictor_measured=False,
    ),
)

#: The hit itself, stated before the caveat.
A_CYCLE_NONSPECIFIC_AGENT_FAILED_IN_BOTH: str = (
    "Report 365 predicted that if CTVT resistance is kinetic then agents which do not require mitosis "
    "should rescue it, and named as its falsifier a CYCLE-NONSPECIFIC AGENT FAILING ON A RESISTANT "
    "CASE. DOXORUBICIN INTERCALATES, IS CYCLE-PHASE-NONSPECIFIC, AND FAILED IN BOTH DOGS: a transient "
    "partial response then local progression in case 1, NO MEASURABLE RESPONSE AT ALL in case 2. "
    "Radiotherapy, also cycle-independent, bought only a partial response before a new metastatic "
    "site appeared within a month. Resistance here survived three mechanistically distinct "
    "modalities, so THE KINETIC ACCOUNT IS INSUFFICIENT ALONE."
)

#: The caveat, which is a limit on the evidence and not a rescue of the hypothesis.
WHY_THIS_IS_NOT_A_CLEAN_FALSIFICATION: str = (
    "THE PREDICTOR WAS NEVER MEASURED IN THESE DOGS. No mitotic count, anisokaryosis grade or "
    "binucleation status is reported, so neither case was cytologically predicted resistant in the "
    "sense PMID 40159428 defines, and the falsifier as written asks for a predicted case. Saying so "
    "is a limit on the evidence, NOT A RESCUE: what the series establishes is insufficiency, because "
    "the same tumour defeated a spindle poison, an intercalator and ionising radiation. The paper "
    "names the live alternative -- resistance may be conferred by alteration in tumour genetic or "
    "epigenetic state OR BY FAILURE OF THE HOST IMMUNE SYSTEM TO EXECUTE CHEMOTHERAPY-TRIGGERED "
    "IMMUNE-MEDIATED TUMOUR REGRESSION. If vincristine's effect in CTVT is partly immune-mediated "
    "rather than purely cytotoxic, a low mitotic count may mark a tumour state that also resists "
    "immune clearance, making report 365's reading ONE OF AT LEAST TWO LIVE MECHANISMS rather than "
    "the mechanism."
)

#: Report 363's population claim, widened rather than withdrawn.
THE_PROGRESSING_POPULATION_IS_WIDER_THAN_REPORT_363_SAID: str = (
    "Report 363 named the progressing population as PUPPIES AND IMMUNOSUPPRESSED DOGS, following "
    "PMID 14535580. THESE TWO DOGS WERE NEITHER. Their authors state there is no reason to believe "
    "either was immune deficient -- unrelated animals in a domestic setting with good veterinary "
    "access, unlike free-ranging street dogs -- and conclude that treatment failure was likely "
    "TUMOUR-INTRINSIC. The earlier claim was too narrow. It is WIDENED, not withdrawn: host "
    "immunosuppression is one route to progression and a tumour-intrinsic resistant lineage is "
    "another, and the second needs no immune defect in the host at all."
)

#: A proposition only a transmissible cancer permits, recorded as untested.
THE_LINEAGE_HYPOTHESIS_IS_UNTESTED: str = (
    "The authors raise a possibility with no analogue in a host-derived tumour: that chemoresistance "
    "and metastatic potential were ACQUIRED BY CASE 1 UNDER PARTIAL TREATMENT AND THEN PHYSICALLY "
    "TRANSMITTED TO CASE 2 as living cells. In a clonally transmissible cancer a resistant subclone "
    "selected in one host can become the inoculum for the next, which makes treatment of one dog an "
    "epidemiological act. Case 2 was infected DESPITE CASTRATION, at the base of the penis, "
    "indicating transmission during vaginal penetration: neutering does not interrupt it. THE TEST: "
    "sequence paired tumours from a transmission pair and ask whether resistance-associated variants "
    "in the recipient were already present in the donor after treatment. UNTESTED, and recorded as "
    "untested."
)


def the_prediction_took_a_hit() -> dict[str, object]:
    """Report the damage to reports 363 and 365, and the unchanged row.

    Returns the count of cycle-nonspecific failures, whether the cytological predictor was measured
    in either dog, and the open row.
    """
    failures = tuple(
        agent for case in THE_TRANSMISSION_PAIR for agent in case.cycle_nonspecific_failures
    )
    return {
        "dogs_followed_to_progression": len(THE_TRANSMISSION_PAIR),
        "cycle_nonspecific_failures": len(failures),
        "predictor_measured_in_any": any(c.predictor_measured for c in THE_TRANSMISSION_PAIR),
        "kinetic_account_sufficient": False,
        "report_363_population_claim": "widened, not withdrawn",
        "is_a_median": False,
        "open_rows": ("ctvt",),
    }
