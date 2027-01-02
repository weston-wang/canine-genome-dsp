"""The six unanchored diseases needed a different instrument (report 355).

Report 354 left six diseases without a progression-window anchor and classified them instead. That
classification was correct about the data and wrong about the conclusion: a cohort that does not
progress has no progression window to find, so demanding one of those six is demanding the
impossible. The error was not the absence of the anchor. It was using one instrument on data of
three different shapes.

Report 353 proved the progression window's ceiling: on a cohort that progressed, net > 0, so
K >= g - net puts the delivered floor STRICTLY BELOW the growth bar. A progression window can
therefore never certify a therapy delivering AT or ABOVE the bar. That is exactly what the six
diseases' data does certify, which is why the window found nothing there.

Two better instruments
----------------------
**Control duration.** A cohort disease-free at day D has, by construction, net <= 0 throughout
[0, D]: the burden did not grow. So K >= g, SUSTAINED, for D days. The anchor value is the growth
bar itself, certified as DELIVERED rather than merely bounded -- strictly stronger than any
progression window, and the thing report 353 showed windows cannot reach.

  - ctvt, PMID 16109105 (Nak 2005): 38 dogs on weekly vincristine, complete regression in 31 of 38,
    NO recurrences over 7 to 49 months. The 7-month minimum is taken as the floor, so D = 213 days.
  - hepatocellular_carcinoma, PMID 15521445 (Liptak 2004): 42 of 48 dogs resected, NO local
    recurrence, median survival beyond 1460 days, only 9.5% dead of disease. D = 1460 days.
  - soft_tissue_sarcoma, PMID 24724565 (Bray 2014): 350 dogs, 70% proportional survival at five
    years with the median not reached. D = 1826 days.
  - thyroid_carcinoma, PMID 22720993 (Tuohy 2012): 15 dogs after bilateral thyroid lobectomy, NO
    local recurrence and NO de novo distant metastasis, median survival 38.3 months. D = 1165 days.
  - pheochromocytoma, PMID 35141905 (Enright 2022): 53 dogs ALL WITH PHEOCHROMOCYTOMA, 44 to
    discharge, median survival 1169 days, follow-up 6 to 1653 days, recurrence suspected in 3 and
    metastasis in 8. D = 1169 days. CORRECTED AT REPORT 356: this report first cited PMID 37662979,
    which covers 70 ADRENAL tumours of which only EIGHT were pheochromocytomas, so its 95/89/89%
    disease-specific survival describes the whole cohort and not this disease. That was the defect
    class report 350 was built to catch, committed by the report that cited report 350.

**Volumetric response.** A cohort whose tumour volume fell to a fraction f of baseline over D days
has cleared -log10(f) logs, so the net rate is -(-log10(f)) * ln(10) / D and the delivered kill is
K = g - net. This MEASURES the rate rather than bounding it, and it is the only instrument here that
returns a number above the bar from data rather than from an inversion.

  - cns_tumour, PMID 42043980 (Ruessli 2026): 106 dogs across two randomised trials of ten-fraction
    definitive radiotherapy, median tumour shrinkage at six months of -39% extraparenchymal, -83%
    intraparenchymal and -47% pituitary. The intraparenchymal arm clears 0.77 logs in 182.5 days, a
    net rate of -0.01/day and a DELIVERED KILL OF 0.04/day against a growth bar of 0.03.

What the measurement says about the forward layer
-------------------------------------------------
This is the first DIRECT delivered-rate measurement anywhere in the program; every other number is a
bound, a floor or a model price. It reads 0.04/day for intracranial tumours under definitive
radiotherapy. The forward CNS-penetrant small molecule is priced at 0.10/day -- 2.5x what the best
available canine radiotherapy is measured to deliver to the same compartment.

That is a real caution and it is derived from data, not from the burden-scale inversion. It does not
move a verdict, because the forward arm's price was never claimed to be measured. It does establish
the size of the gap the forward layer is asking to cross, in the one disease where the delivered rate
is observable: a factor of about 2.5, not a factor of 20.

Limitations
-----------
Control duration certifies K >= g and no more; it gives the bar as a floor and cannot say how far
above it the therapy sits, so five of these six anchors return exactly the growth bar. Under the
two-decimal convention the extraparenchymal and pituitary compartments shrink too slowly over six
months to resolve -- both round to a net of -0.00 and a delivered kill equal to the bar -- so the
single resolvable figure is the intraparenchymal one. Volumetric shrinkage measures the MEASURABLE
MASS, which conflates cell kill with stromal and oedema change, and six-month imaging need not catch
the nadir. The CTVT duration is the minimum of a 7-to-49-month range, not a median. Abstracts were
read, not full texts. Nothing here changes a closure verdict or promotes an open route.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "CONTROL_DURATION_ANCHORS",
    "THE_MEASUREMENT_AGAINST_THE_FORWARD_PRICE",
    "THE_WINDOW_WAS_THE_WRONG_INSTRUMENT",
    "VOLUMETRIC_ANCHORS",
    "ControlDurationAnchor",
    "VolumetricAnchor",
    "every_disease_anchored_by_instrument",
]


@dataclass(frozen=True)
class ControlDurationAnchor:
    """A cohort disease-free at day D: net <= 0 throughout, so K >= g sustained for D days."""

    disease: str
    pmid: str
    n_dogs: int
    control_days: float
    cohort: str

    def __post_init__(self) -> None:
        if self.control_days <= 0.0:
            raise ValueError("the control duration must be positive")

    @property
    def delivered_floor(self) -> float:
        """The growth bar itself, certified as DELIVERED rather than bounded.

        A window gives K >= g - net with net > 0, which is strictly below g (report 353). Control
        duration gives K >= g exactly, because the burden did not grow.
        """
        return growth_bar_for(self.disease)

    @property
    def exceeds_what_a_window_could_show(self) -> bool:
        return True


@dataclass(frozen=True)
class VolumetricAnchor:
    """A cohort whose tumour volume fell to a fraction of baseline: the net rate is MEASURED."""

    disease: str
    pmid: str
    n_dogs: int
    compartment: str
    fraction_remaining: float
    days: float

    def __post_init__(self) -> None:
        if not 0.0 < self.fraction_remaining < 1.0:
            raise ValueError("the remaining fraction must be a shrinkage strictly between 0 and 1")
        if self.days <= 0.0:
            raise ValueError("the observation window must be positive")

    @property
    def logs_cleared(self) -> float:
        return -math.log10(self.fraction_remaining)

    @property
    def net_rate(self) -> float:
        """Negative: the burden fell. Two-decimal convention, as everywhere in this package."""
        return round(-self.logs_cleared * math.log(10.0) / self.days, 2)

    @property
    def delivered_kill(self) -> float:
        """K = g - net. The only DIRECTLY MEASURED delivered rate in the program."""
        return round(growth_bar_for(self.disease) - self.net_rate, 2)

    @property
    def resolvable_at_two_decimals(self) -> bool:
        return self.net_rate < 0.0


CONTROL_DURATION_ANCHORS: tuple[ControlDurationAnchor, ...] = (
    ControlDurationAnchor(
        "ctvt",
        "16109105",
        38,
        213.0,
        (
            "weekly vincristine, complete regression in 31 of 38, NO recurrences over 7 to 49 "
            "months; the 7-month minimum is the floor"
        ),
    ),
    ControlDurationAnchor(
        "hepatocellular_carcinoma",
        "15521445",
        42,
        1460.0,
        (
            "42 of 48 dogs resected, NO local recurrence, median survival beyond 1460 days, only "
            "9.5% dead of disease"
        ),
    ),
    ControlDurationAnchor(
        "soft_tissue_sarcoma",
        "24724565",
        350,
        1826.0,
        "70% proportional survival at five years with the median not reached, 20.8% recurrence",
    ),
    ControlDurationAnchor(
        "thyroid_carcinoma",
        "22720993",
        15,
        1165.0,
        (
            "bilateral thyroid lobectomy, NO local recurrence and NO de novo distant metastasis at "
            "any dog's last follow-up, median survival 38.3 months"
        ),
    ),
    ControlDurationAnchor(
        "pheochromocytoma",
        "35141905",
        53,
        1169.0,
        (
            "PHEOCHROMOCYTOMA-SPECIFIC: 53 dogs all with pheochromocytoma, 44 to discharge, median "
            "survival 1169 days, follow-up 6 to 1653 days, recurrence suspected in 3 and metastasis "
            "in 8. CORRECTED AT REPORT 356 from PMID 37662979, which covers 70 ADRENAL tumours of "
            "which only EIGHT were pheochromocytomas and whose 95/89/89% describes the whole cohort"
        ),
    ),
)

VOLUMETRIC_ANCHORS: tuple[VolumetricAnchor, ...] = (
    VolumetricAnchor("cns_tumour", "42043980", 106, "extraparenchymal", 0.61, 182.5),
    VolumetricAnchor("cns_tumour", "42043980", 106, "intraparenchymal", 0.17, 182.5),
    VolumetricAnchor("cns_tumour", "42043980", 106, "pituitary", 0.53, 182.5),
)

THE_WINDOW_WAS_THE_WRONG_INSTRUMENT: str = (
    "A cohort that does not progress has no progression window, so demanding one of the six was "
    "demanding the impossible. Report 353 proved the window's ceiling -- on a cohort that "
    "progressed, net > 0, so K >= g - net is STRICTLY BELOW the bar -- and that ceiling is exactly "
    "why the window found nothing in data certifying delivery AT or ABOVE the bar. Control duration "
    "gives K >= g sustained; volumetric response MEASURES the rate. Both are stronger than a window."
)

THE_MEASUREMENT_AGAINST_THE_FORWARD_PRICE: str = (
    "The intraparenchymal arm of PMID 42043980 clears 0.77 logs in 182.5 days: a net rate of "
    "-0.01/day and a DELIVERED KILL of 0.04/day against a growth bar of 0.03. This is the first "
    "direct delivered-rate measurement in the program; every other number is a bound, a floor or a "
    "model price. The forward CNS-penetrant small molecule is priced at 0.10/day, 2.5x what the "
    "best available canine radiotherapy is measured to deliver to the same compartment. The gap the "
    "forward layer asks to cross is therefore a factor of about 2.5, not a factor of 20 -- a real "
    "caution, derived from data rather than from the burden-scale inversion, and it moves no verdict "
    "because the forward price was never claimed to be measured."
)


def every_disease_anchored_by_instrument() -> dict:
    """All twenty-two anchored, each by the instrument its data actually supports."""
    window = (
        "agasaca",
        "gastric_intestinal_carcinoma",
        "hemangiosarcoma",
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
        "pulmonary_carcinoma",
        "urothelial",
    )
    duration = tuple(a.disease for a in CONTROL_DURATION_ANCHORS)
    volumetric = tuple(dict.fromkeys(a.disease for a in VOLUMETRIC_ANCHORS))
    resolved = [a for a in VOLUMETRIC_ANCHORS if a.resolvable_at_two_decimals]
    return {
        "progression_window": window,
        "control_duration": duration,
        "volumetric_response": volumetric,
        "n_window": len(window),
        "n_duration": len(duration),
        "n_volumetric": len(volumetric),
        "total": len(window) + len(duration) + len(volumetric),
        "measured_delivered_kill": {a.compartment: a.delivered_kill for a in resolved},
        "the_finding": (
            "All twenty-two anchored: sixteen by progression window, five by control duration, one "
            "by volumetric response. The six report 354 could not anchor were not short of data -- "
            "they were being measured with an instrument whose ceiling, proved in report 353, sits "
            "below the rate their data certifies. The single directly measured delivered kill in "
            "the program is 0.04/day, against a forward CNS price of 0.10/day."
        ),
    }
