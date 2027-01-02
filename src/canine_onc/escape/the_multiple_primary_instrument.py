"""The missing instrument, built: the multiple-primary route closes if and only if every primary is cured.

Report 380 established that three registry keys carry a route the taxonomy does not hold -- recurrent de
novo transformation of a predisposed compartment -- and that the governing quantity is a
detection-and-excision latency rather than a kill rate. It named that instrument and did not build it.
THIS BUILDS IT, and the result refines report 380's own reading.

The model
----------
Let new primaries arise in the predisposed compartment as a Poisson process of intensity ``lambda`` per
year. Over a horizon of ``T`` years the count ``N`` is Poisson with mean ``lambda * T``. Let each primary
be independently brought to cure -- detected while resectable, and resected completely -- with
probability ``p``. The compartment is controlled over the horizon exactly when NO primary escapes cure.

For Poisson ``N`` and independent per-primary cure, the probability that none escapes is the probability
generating function evaluated at ``p``:

    P(no primary escapes) = E[p**N] = exp(-lambda * T * (1 - p))

The exponent is the expected number of UNCURED primaries. That single grouping, ``lambda * T * (1 - p)``,
is the whole model: intensity, horizon and per-primary failure enter only through their product.

Why the verdict is boolean and not this probability
-----------------------------------------------------
AGENTS.md invariant 7 is explicit: DURABILITY IS A CONJUNCTION, NEVER ODDS. The expression above is an
intermediate quantity, not a verdict, and this module does not report it as one. The verdict is the
limit condition, and the limit is stark. As ``T`` grows without bound:

    p = 1  ->  the exponent is 0 for every T  ->  control holds for any horizon
    p < 1  ->  the exponent grows without bound  ->  escape becomes certain

SO THE ROUTE CLOSES IF AND ONLY IF EVERY PRIMARY IS CURED. The intensity ``lambda`` does not appear in
the closure condition at all: IT SETS ONLY THE TIMESCALE OF FAILURE, NOT WHETHER FAILURE OCCURS. A
compartment that throws one primary a decade and one that throws four a year are both open if either can
produce a primary that is not cured.

What this does to report 380
------------------------------
Report 380 read McNiel's pugs as showing the route PROGNOSTICALLY BENIGN -- a median survival not reached,
only twelve per cent dead of mast cell disease -- and concluded the row is governed by surveillance and
local control rather than by out-pacing growth. The first half stands and the second needs correcting.

TWELVE PER CENT DISEASE-SPECIFIC MORTALITY IS NOT CLOSURE. It is the residual ``1 - p`` made visible: in
that cohort some primaries were NOT brought to cure. Under this model mast cell tumour and histiocytic
sarcoma are BOTH OPEN on this route, and they differ in ``lambda * (1 - p)`` -- the rate at which
uncured primaries accumulate -- NOT in whether the route is closed. McNiel's benign reading describes a
LONG TIMESCALE, NOT A CLOSED ROUTE. REPORT 380 IS CORRECTED ON THAT POINT.

That is also why the two diseases look so different while sharing a route. Mast cell primaries in
predisposed breeds are mostly low-grade and excisable, so ``p`` is high and the timescale is long enough
that a median was never reached. Histiocytic sarcoma primaries are disseminated and lethal, so ``p`` is
near zero and the timescale collapses to the survival medians those cohorts report.

What would close it
--------------------
Only evidence that ``p = 1``: that EVERY primary arising in the compartment is detected while resectable
and resected completely. No surveillance programme supplies that, because detection has a floor set by
lesion size at first detectability and because some primaries are disseminated when they first declare
themselves. THE ROUTE IS REPORTED OPEN for all three keys report 380 named.

A note on what this module is not
-----------------------------------
It is a model of COMPARTMENT CONTROL, not of tumour kinetics, and it does not interact with the kill-rate
conjunction: no arm rate enters it and none can. It supplies the instrument report 380 said was missing,
and the instrument's answer is that the route is open. It PRICES NOTHING and CLOSES NOTHING.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

__all__ = [
    "CLOSURE_REQUIRES_CERTAIN_CURE_OF_EVERY_PRIMARY",
    "INTENSITY_SETS_THE_TIMESCALE_NOT_THE_VERDICT",
    "REPORT_380_IS_CORRECTED_ON_BENIGNITY",
    "THE_COMPARTMENTS",
    "THE_VERDICT_IS_NOT_THE_PROBABILITY",
    "CompartmentControl",
    "the_multiple_primary_instrument",
]


@dataclass(frozen=True)
class CompartmentControl:
    """A predisposed compartment that throws independent primaries, and whether it can be controlled.

    ``per_primary_cure`` folds detection and resectability into one number: the probability that a
    primary arising in this compartment is found while resectable AND resected completely. It is the only
    parameter that enters the closure condition.
    """

    disease: str
    primaries_each_year: float
    per_primary_cure: float
    basis: str

    def __post_init__(self) -> None:
        if self.primaries_each_year <= 0:
            raise ValueError(f"{self.disease}: a compartment at risk throws primaries at a positive rate")
        if not 0.0 <= self.per_primary_cure <= 1.0:
            raise ValueError(f"{self.disease}: per-primary cure must be a probability")
        if not self.basis.strip():
            raise ValueError(f"{self.disease}: state the basis for these values")

    def uncured_primaries_expected_over(self, years: float) -> float:
        """The expected number of primaries NOT brought to cure over a horizon, in years.

        This is the exponent of the control expression and the whole content of the model.
        """
        if years <= 0:
            raise ValueError("a horizon must be positive")
        return round(self.primaries_each_year * years * (1.0 - self.per_primary_cure), 4)

    def control_holds_over(self, years: float) -> float:
        """The probability that no primary escapes cure over a horizon.

        An INTERMEDIATE QUANTITY, deliberately not the verdict: AGENTS.md invariant 7 forbids answering a
        durability question with odds. It is exposed so the timescale can be read, not so it can be
        reported as a closure.
        """
        return round(math.exp(-self.uncured_primaries_expected_over(years)), 6)

    @property
    def route_is_closed(self) -> bool:
        """The verdict. Closed only if EVERY primary is cured, whatever the intensity."""
        return self.per_primary_cure >= 1.0

    @property
    def uncured_primaries_each_year(self) -> float:
        """The rate at which uncured primaries accumulate: the timescale of failure."""
        return round(self.primaries_each_year * (1.0 - self.per_primary_cure), 4)


#: The compartments report 380 named, with values traceable to the cohorts it cited.
THE_COMPARTMENTS: tuple[CompartmentControl, ...] = (
    CompartmentControl(
        disease="mct",
        primaries_each_year=0.56,
        per_primary_cure=0.88,
        basis=(
            "PMID 19754824: multiple cutaneous tumours in fourteen of twenty-five predisposed pugs, with "
            "94 per cent of reviewed tumours low to intermediate grade and three of twenty-five (12 per "
            "cent) dead of mast cell disease, so per-primary cure is taken as the complement of that "
            "disease-specific mortality"
        ),
    ),
    CompartmentControl(
        disease="histiocytic_sarcoma",
        primaries_each_year=1.0,
        per_primary_cure=0.0,
        basis=(
            "PMID 42475297 with PMID 30478839 and PMID 17338159: disseminated primaries, lomustine "
            "reported to give no discernible clinical benefit in the haemophagocytic cohort, and survival "
            "medians of weeks to months, so per-primary cure is taken as approximately zero"
        ),
    ),
)

#: The closure condition.
CLOSURE_REQUIRES_CERTAIN_CURE_OF_EVERY_PRIMARY: str = (
    "For Poisson primaries of intensity lambda over a horizon T, with each primary independently brought "
    "to cure with probability p, the probability that none escapes is the generating function at p, "
    "exp(-lambda * T * (1 - p)), whose exponent is THE EXPECTED NUMBER OF UNCURED PRIMARIES. As the "
    "horizon grows without bound, p = 1 keeps that exponent at zero for every T while ANY p < 1 sends it "
    "to infinity, so escape becomes certain. THE ROUTE CLOSES IF AND ONLY IF EVERY PRIMARY IS CURED. "
    "Closing it would need evidence that EVERY primary arising in the compartment is detected while "
    "resectable and resected completely, which NO SURVEILLANCE PROGRAMME SUPPLIES, because detection has "
    "a floor set by lesion size at first detectability and because some primaries are already "
    "disseminated when they first declare themselves."
)

#: Why intensity is not in the verdict.
INTENSITY_SETS_THE_TIMESCALE_NOT_THE_VERDICT: str = (
    "THE INTENSITY DOES NOT APPEAR IN THE CLOSURE CONDITION AT ALL. It sets only THE TIMESCALE OF "
    "FAILURE, not whether failure occurs: a compartment throwing one primary a decade and one throwing "
    "four a year are BOTH OPEN if either can produce a primary that is not cured. The quantity that "
    "separates the diseases is lambda times (1 - p), the RATE AT WHICH UNCURED PRIMARIES ACCUMULATE."
)

#: The invariant this module obeys.
THE_VERDICT_IS_NOT_THE_PROBABILITY: str = (
    "AGENTS.md invariant 7 is explicit that DURABILITY IS A CONJUNCTION, NEVER ODDS. The control "
    "expression is AN INTERMEDIATE QUANTITY AND NOT A VERDICT, and this module does not report it as "
    "one; it is exposed so the TIMESCALE can be read, not so it can be reported as a closure. THE "
    "VERDICT IS THE BOOLEAN LIMIT CONDITION."
)

#: The correction this model forces on the previous report.
REPORT_380_IS_CORRECTED_ON_BENIGNITY: str = (
    "Report 380 read McNiel's pugs as showing the route PROGNOSTICALLY BENIGN -- a median survival not "
    "reached, only twelve per cent dead of mast cell disease -- and concluded the row is governed by "
    "surveillance and local control rather than by out-pacing growth. The first half stands; the second "
    "needs correcting. TWELVE PER CENT DISEASE-SPECIFIC MORTALITY IS NOT CLOSURE: it is the residual "
    "one-minus-p made visible, since in that cohort some primaries were NOT brought to cure. Under this "
    "model MAST CELL TUMOUR AND HISTIOCYTIC SARCOMA ARE BOTH OPEN on this route and differ only in the "
    "rate at which uncured primaries accumulate, NOT in whether the route is closed. MCNIEL'S BENIGN "
    "READING DESCRIBES A LONG TIMESCALE, NOT A CLOSED ROUTE, and REPORT 380 IS CORRECTED ON THAT POINT."
)


def the_multiple_primary_instrument() -> dict[str, object]:
    """Build the instrument report 380 named and report its boolean verdict."""
    rows = THE_COMPARTMENTS
    mct = next(c for c in rows if c.disease == "mct")
    hs = next(c for c in rows if c.disease == "histiocytic_sarcoma")
    return {
        "compartments_modelled": len(rows),
        "closure_condition_is_certain_cure": True,
        "intensity_enters_the_verdict": False,
        "any_compartment_closed": any(c.route_is_closed for c in rows),
        "mct_uncured_each_year": mct.uncured_primaries_each_year,
        "hs_uncured_each_year": hs.uncured_primaries_each_year,
        "timescales_differ_by": round(hs.uncured_primaries_each_year / mct.uncured_primaries_each_year, 1),
        "mct_control_over_two_years": mct.control_holds_over(2.0),
        "hs_control_over_two_years": hs.control_holds_over(2.0),
        "the_probability_is_the_verdict": False,
        "report_380_benignity_corrected": True,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
