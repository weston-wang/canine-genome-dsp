"""CTVT anchored on time to complete remission, and the two measurements bracket the pricing.

Twenty-one diseases carry a median progression window. CTVT does not, and after roughly eight
distinct searches across five reports the reason is mechanical rather than bibliographic. It is
anchored here on a different instrument, named as one.

Why CTVT has no progression window
----------------------------------
CTVT is an allogeneic transmissible cell line, not a host-derived tumour. It is controlled by
MHC-restricted recognition of foreign cells, so its natural history in an immunocompetent dog runs
progressive phase then spontaneous regression, and it is exquisitely vincristine-sensitive. Complete
remission is reached in essentially every treated cohort found: 31 of 38 (PMID 16109105), 20 of 20
(PMID 2366223), 12 of 12 (PMID 32557494), with PMID 9826280 reporting radiotherapy effective even in
chemotherapy-resistant and metastatic cases. The refractory population therefore exists only as
individual case reports -- PMID 38952767 is a single dog whose vulvar tumour cleared on vincristine
and recurred at the uterine stump after a six-month disease-free interval -- because resistance is
too rare for anyone to have assembled a cohort of it. The missing median follows from the disease
being curable, not from the search.

The instrument that fits: time to complete remission
----------------------------------------------------
PMID 32557494 (Ignatenko 2020) treated 12 dogs with nasal transmissible venereal tumour using weekly
vincristine at 0.7 mg/m2, in courses of 4 to 9 cycles with a MEDIAN OF 5, and reached COMPLETE
REMISSION IN ALL TWELVE, all disease-free over a median 23.5 months of follow-up.

Complete remission clears the detectable burden. Clearing it in T days requires

    K - g >= L * ln(10) / T

so at the median of five weekly cycles, T = 35 days, the DELIVERED KILL IS AT LEAST 0.16/day against
a growth bar of 0.03. At the fastest observed course of four cycles it is 0.19/day; at the slowest of
nine, 0.10/day.

This is a RESPONSE-TIME instrument, not a progression window, and it is reported as one. It shares
its logic with report 355's volumetric anchor: both measure a burden that fell, and both therefore
return a delivered rate rather than a bound on growth.

The two measurements bracket the forward pricing
------------------------------------------------
The program now holds two direct delivered-kill measurements, and they fall on opposite sides of the
forward-candidate band:

  - cns_tumour under ten-fraction definitive radiotherapy: 0.04/day (report 355), which is 2.5 times
    BELOW the 0.10/day priced for the forward CNS-penetrant small molecule.
  - ctvt under weekly vincristine: at least 0.16/day, which is 1.23 times ABOVE the 0.13/day priced
    for the fastest forward candidate, the GPX4 inhibitor.

Together they say something neither says alone. The forward band of 0.08 to 0.13/day is not
fantastical: a drug licensed since the 1990s already exceeds its top end in a real dog. But whether
that rate is deliverable depends enormously on the disease and the compartment, and the brain is
where it fails. That is a sharper statement about the forward layer than any inversion in reports 348
to 353 produced, and both halves of it are measured.

The honest caveat is large: CTVT is the most favourable case imaginable for a cytotoxic. It carries
foreign MHC, it is a single clonal lineage transmitted between hosts rather than a heterogeneous
host-derived tumour, and the immune system is already primed against it. Its 0.16/day is an upper
envelope on what cytotoxic delivery can look like, not a typical value, and no other disease in this
package should be priced from it.

Limitations
-----------
Twelve dogs, all with the nasal form, retrospective. The cycle count is a median of a 4-to-9 range,
so the derived figure is a representative value rather than a distribution. The derivation assumes
complete remission corresponds to clearing the lethal-burden span of report 348's scale, which is the
same assumption every burden-scale result in this package rests on; if remission is declared at a
higher residual burden the true delivered kill is lower. Abstracts were read, not full texts. Nothing
here changes a closure verdict or promotes an open route.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "CTVT_REACHED_REMISSION_IN_EVERY_COHORT",
    "CTVT_REMISSION",
    "THE_TWO_MEASUREMENTS_BRACKET_THE_FORWARD_PRICING",
    "WHY_CTVT_HAS_NO_PROGRESSION_WINDOW",
    "RemissionTimeAnchor",
    "every_disease_now_carries_an_anchor",
]


@dataclass(frozen=True)
class RemissionTimeAnchor:
    """Time to complete remission, which measures delivered kill rather than bounding growth."""

    disease: str
    pmid: str
    n_dogs: int
    cycles: int
    cycle_length_days: float
    cohort: str

    def __post_init__(self) -> None:
        if self.cycles <= 0 or self.cycle_length_days <= 0.0:
            raise ValueError("the course must be positive")

    @property
    def clearance_span(self) -> float:
        return self.cycles * self.cycle_length_days

    @property
    def delivered_kill_floor(self) -> float:
        """K >= g + L*ln(10)/T, because complete remission cleared the detectable burden."""
        excess = lethal_burden_upper_bound_logs() * math.log(10.0) / self.clearance_span
        return round(growth_bar_for(self.disease) + excess, 2)


#: The anchor for the twenty-second disease, on a response-time instrument.
CTVT_REMISSION: RemissionTimeAnchor = RemissionTimeAnchor(
    "ctvt",
    "32557494",
    12,
    5,
    7.0,
    (
        "nasal transmissible venereal tumour, weekly vincristine at 0.7 mg/m2, courses of 4 to 9 "
        "cycles with a MEDIAN OF 5, COMPLETE REMISSION IN ALL TWELVE, all disease-free over a median "
        "23.5 months of follow-up (range 12 to 56)"
    ),
)

#: Why the progression window does not exist for this disease, from the literature itself.
CTVT_REACHED_REMISSION_IN_EVERY_COHORT: tuple[str, ...] = (
    (
        "PMID 16109105 (Nak 2005): complete regression in 31 of 38 dogs, no recurrences over 7 "
        "to 49 months."
    ),
    (
        "PMID 2366223 (Amber 1990): complete remission in ALL 20 dogs on weekly intravenous "
        "vincristine, 1 recurring inside twelve months."
    ),
    "PMID 32557494 (Ignatenko 2020): complete remission in ALL 12 dogs with the nasal form.",
    (
        "PMID 9826280 (Rogers 1998): radiotherapy effective in 4 cases RESISTANT to chemotherapy, and "
        "the tumour often curable despite extragenital primaries or metastasis."
    ),
    (
        "PMID 38952767 (Ball 2024): a SINGLE dog whose vulvar tumour cleared on vincristine and "
        "recurred at the uterine stump after a six-month disease-free interval. The refractory "
        "population exists only as case reports like this one, which is why no cohort of it has been "
        "assembled and no median can be computed."
    ),
)

WHY_CTVT_HAS_NO_PROGRESSION_WINDOW: str = (
    "CTVT is an allogeneic transmissible cell line, not a host-derived tumour. It carries foreign "
    "MHC, is controlled by MHC-restricted recognition, regresses spontaneously in immunocompetent "
    "dogs after a progressive phase, and is exquisitely vincristine-sensitive. Complete remission is "
    "reached in essentially every treated cohort in the literature, so the refractory population "
    "exists only as individual case reports and no cohort of it has been assembled. The missing "
    "median follows from the disease being curable, not from the search, after roughly eight "
    "distinct searches across five reports."
)

THE_TWO_MEASUREMENTS_BRACKET_THE_FORWARD_PRICING: str = (
    "The program holds two direct delivered-kill measurements and they fall on opposite sides of the "
    "forward-candidate band. cns_tumour under ten-fraction definitive radiotherapy gives 0.04/day "
    "(report 355), 2.5 times BELOW the 0.10/day priced for the forward CNS-penetrant small molecule. "
    "ctvt under weekly vincristine gives at least 0.16/day, 1.23 times ABOVE the 0.13/day priced for "
    "the fastest forward candidate. Together: the forward band of 0.08 to 0.13/day is not "
    "fantastical, since a drug licensed since the 1990s already exceeds its top end in a real dog, "
    "but whether that delivery is achievable depends enormously on the disease and the compartment, "
    "and the brain is where it fails. The caveat is large -- CTVT carries foreign MHC and is a single "
    "clonal lineage with the immune system already primed against it, so 0.16/day is an upper "
    "envelope on cytotoxic delivery and no other disease here should be priced from it."
)


def every_disease_now_carries_an_anchor() -> dict:
    """Twenty-one by median progression window, CTVT by time to complete remission."""
    window = (
        "agasaca",
        "cns_tumour",
        "gastric_intestinal_carcinoma",
        "hemangiosarcoma",
        "hepatocellular_carcinoma",
        "histiocytic_sarcoma",
        "insulinoma",
        "leukemia",
        "lymphoma",
        "mammary",
        "mct",
        "melanoma",
        "multiple_myeloma",
        "nasal_carcinoma",
        "oral_scc",
        "osteosarcoma",
        "pheochromocytoma",
        "pulmonary_carcinoma",
        "soft_tissue_sarcoma",
        "thyroid_carcinoma",
        "urothelial",
    )
    return {
        "median_progression_window": window,
        "time_to_complete_remission": ("ctvt",),
        "n_window": len(window),
        "n_remission": 1,
        "total": len(window) + 1,
        "ctvt_delivered_kill_floor": CTVT_REMISSION.delivered_kill_floor,
        "cns_delivered_kill_measured": 0.04,
        "the_finding": (
            "All twenty-two diseases carry a quantitative anchor: twenty-one a median progression "
            "window, and CTVT a time to complete remission of 35 days in 12 dogs, implying a "
            "delivered kill of at least 0.16/day. CTVT's progression window does not exist because "
            "the disease is curable, which the literature shows directly rather than by assumption. "
            "The two direct measurements in the program -- 0.04/day for the brain and at least "
            "0.16/day for CTVT -- bracket the forward-candidate band, so the forward pricing is "
            "reachable in principle and compartment-limited in practice."
        ),
    }
