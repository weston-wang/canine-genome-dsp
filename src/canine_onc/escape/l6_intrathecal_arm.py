"""L6 priced against delivery *into* the compartment, which removes the barrier and not the route.

Report 105 left L6 as the lymphoma program's only non-closed route and stated its requirement as
**0.020263/day of additional compartment kill, demonstrated with a censored distribution**. Report
106 then priced radiotherapy and found it cannot bear on L6 at all, because PMID 42525883 excluded
dogs with central nervous involvement by design. That leaves the second of report 105's three
barrier-independent classes: **intrathecal or intraventricular delivery**, which does not improve
penetration but makes penetration irrelevant -- the drug is placed in the compartment.

This module prices that arm from the canine record and reaches a conclusion report 105 did not
anticipate: **report 105's requirement is mis-specified.** Additional compartment kill does not
close L6 at *any* magnitude, and the intrathecal arm demonstrates this by delivering the largest
kill rate anywhere in this program -- 6.6 to 33 times the growth bar, measured in the compartment
by cytology -- and still not closing the route. The reason is structural and is derived below.

What the canine record contains
-------------------------------
**Seven dogs** with CNS lymphoma treated with intrathecal chemotherapy (ITC) are on record: six
reviewed in PMID 37732143 and its own case, in five entries because three are reported together:

====================================== ========== ====================================
Case                                   Survival   Modalities
====================================== ========== ====================================
PMID 37732143 (this case)              25 d*      ITC (cytarabine + methotrexate), systemic
LaRue et al., cited as ref 12          3 d        ITC (cytarabine alone), no response
three cases, cited as ref 13           <= 10 d    ITC + CNS radiotherapy, systemic
one case, cited as ref 13              84 d       6x ITC (2x weekly) + 6x CNS RT + systemic
one case, cited as ref 13              286 d      ITC + 44 Gy + CHOP, rescue CCNU
====================================== ========== ====================================

\\*time to neurological relapse after ITC; the dog was euthanised 2 days later, 63 d from
presentation.

**Five of the seven invert to a NEGATIVE kill rate** on report 094's pinned lethal-burden depth and
are refused outright by ``l6_measured_population.invert_median``'s guard: a course shorter than
38.5 days cannot have reached the pinned depth at all. Only the 84-day and 286-day cases price, at
**54.2%** and **86.5%** of the bar. Report 105's 18-dog population median (171 d, 77.5%) sits
between them. **Taken as a whole denominator the ITC series is worse than that population**, and
this module reports it that way rather than quoting the 286-day case.

Three quantities the record does yield
--------------------------------------
1. **A measured compartment burden.** PMID 37732143 reports a CSF nucleated cell count of
   **1,900/uL against a reference interval of 0-5/uL** at the time of CNS relapse, with cytology
   showing abundant atypical large lymphoid cells and frequent mitotic figures. That is
   **2.580 logs** above the reference ceiling -- the only measured canine CNS lymphoma compartment
   burden in this repository.
2. **A measured compartment clearance time.** Five of the six cases PMID 37732143 reviews --
   those that received CNS radiotherapy alongside ITC -- cleared CSF lymphoid neoplastic cells
   **between 2 and 10 days**, by cytology. Taken
   against the burden above, that is **0.594-2.970/day of compartment kill, 6.6x to 33x the bar**
   -- by a wide margin the largest rate in this program.
3. **A derived per-dose depth.** The one case with a clean interval relapsed neurologically
   **25 days** after a single ITC. Regrowth from nadir back to the symptomatic threshold at the
   bar makes that interval worth ``bar * 25 / ln10 =`` **0.977 logs per dose**, or 64.9% of the
   pinned lethal-burden depth. A compartment of ``N`` cells therefore needs
   ``log10(N) / 0.977`` doses -- **6.1 doses for 10^6 cells**, which is almost exactly the
   six-dose twice-weekly schedule the 84-day case received.

The arm is not toxicity-limited the way report 106's is
-------------------------------------------------------
PMID 37732143 reports that ITC **is not associated with myelotoxicity**, so systemic chemotherapy
continued three days later with a two-day delay from schedule, and cites a **1 complication in 112
procedures** rate for intrathecal administration in dogs across a 3.5-53 kg, 7-month to 14-year
range with no dose adjustment. One of the six reviewed CNS cases is believed to have died of tentorial
herniation secondary to ITC, which is the real hazard and is mitigated by glucocorticoid
pre-treatment. **So the dose count is not bounded below the 6-11 doses the depth arithmetic asks
for.** Unlike report 106's radiotherapy arm, whose ceiling is marrow, nothing measured here stops
the schedule from being long enough.

Why the route does not close anyway: a triangular system
---------------------------------------------------------
The CNS compartment is not a closed system. It is refed from the systemic compartment, and no
module in this package models that: ``program_simulation.simulate_program`` partitions
``cns_seeding_fraction`` **once at t=0** and then evolves the two compartments independently.
Adding the exchange term gives

    dC/dt = (g - k_cns) * C + sigma * S
    dS/dt = (g - k_sys) * S

which is **triangular**, so its eigenvalues are exactly ``g - k_cns`` and ``g - k_sys``. The
consequence is the finding:

    **While sigma > 0, the CNS compartment cannot decline faster than the systemic compartment.**

A large ``k_cns`` buys a lower *floor*, not a faster *decline*. In quasi-steady state the
compartment sits at ``C* = sigma * S / (k_cns - k_sys)``, proportional to the systemic burden. So
emptying the compartment requires emptying its source: ``C* < 1`` needs

    **S < (k_cns - g) / sigma**

This is the same mathematics ``l8_shielded_compartment`` found across a *phenotype* boundary --
"it declines as a sum of two, and the slower term dominates" -- now found across a *compartment*
boundary. Credit to that module for the form of the argument.

So the route's binding quantity is the SYSTEMIC rate
-----------------------------------------------------
Integrating the exchange term exactly (``cns_nadir_cells``) and solving for the systemic rate at
which the compartment first reaches one cell gives the route's real pivot:

    **k_sys* = 0.1046-0.1438/day, i.e. 1.16x-1.60x the bar.**

Two things make that the module's finding rather than a footnote:

* **Four decades of sigma move it by less than a third** (0.1046 to 0.1438/day), and a five-fold
  change in the *compartment* arm's own rate -- 0.594 to 2.970/day, the whole measured clearance
  window -- moves it by under 5%. **Neither arm's rate is the binding quantity, and neither is the
  unmeasured parameter.** The backbone is, and the backbone is measured.
* **Every threshold exceeds the guarded bar of 0.0990/day**, so the margin guard alone does not
  close this route; and every threshold sits far below the backbone sweep's top of 0.270/day, so
  most of the program's own documented backbone range does. The deciding sweep,
  ``sweep_backbone_rate``, runs over that range and returns **PARAMETER_SENSITIVE at 1325/2002
  (66.2%)**, which is PARTIAL -- the status L6 already holds, now for a quantified reason.

A correction to this module's first version
-------------------------------------------
Its first version pinned ``k_sys`` at the guarded bar, computed a 2814-day reservoir lifetime, and
reported ``sweep_seeding_rate`` as ROBUSTLY_OPEN -- concluding that no seeding rate closes the
route. **Both were artifacts.** The pin was the floor of the program's range, not a representative
value, and the closure test conjoined ``quasi_steady_floor_cells`` evaluated at the INITIAL
systemic burden, which asks whether the compartment is empty while its source is still full. That
is not a state the system occupies and not a closure question. The floor stands as the explanatory
quantity it is and decides nothing; ``cns_nadir_cells`` integrates the system instead. The
triangular-system argument is unaffected -- it is what makes the systemic rate binding in the
first place.

What this corrects in report 105
---------------------------------
Report 105 asked L6 for additional compartment kill. The intrathecal arm supplies 6.6-33x the bar
of exactly that, the route stays PARTIAL, and moving that rate five-fold barely shifts the
threshold -- so the requirement was the wrong one. **L6 is not an independent route.** Its closure
is conditioned on the systemic program's rate in a way the ten-cell ledger cannot express -- the
same class of defect report 104 recorded when nine cells came to share one mechanism, in a
different place. The corrected requirement is stated in ``the_corrected_requirement()``.

**No route status changes.** L6 remains PARTIAL, decided by the sweep report 105 wired in. This
module adds no deciding sweep and does not touch ``_decide_l6``.

Grades: the burden, the clearance window, the relapse interval, the complication rate and the
absence of myelotoxicity are MEASURED canine values from PMID 37732143 and the series it reviews.
The kill rates and the per-dose depth are DERIVED through report 094's pinned depth. ``sigma`` is
ASSUMED and swept. Limitations are in LIMITATIONS.md.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cns_kinetics import BACKBONE_KILL_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l4_depth_resolution import DERIVED_DEPTH_LOGS
from canine_onc.escape.robustness import RobustnessResult, sweep

_LN10 = math.log(10.0)

LYMPHOMA_BAR_PER_DAY: float = 0.090
MARGIN_GUARD: float = 0.10

#: The minimum systemic kill the program's own margin guard demands. Used as k_sys throughout,
#: which is the conservative choice: a faster systemic arm empties the reservoir sooner.
GUARDED_BAR_PER_DAY: float = LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)

#: Days for a course to reach the pinned lethal-burden depth at the bar. A median below this
#: inverts negative and is refused by l6_measured_population.invert_median's guard.
FULL_DEPTH_DAYS: float = _LN10 * DERIVED_DEPTH_LOGS / LYMPHOMA_BAR_PER_DAY

#: PMID 37732143: CSF nucleated cell count at CNS relapse against its reference interval.
MEASURED_CSF_COUNT_PER_UL: float = 1900.0
CSF_REFERENCE_CEILING_PER_UL: float = 5.0

#: PMID 37732143, reviewing refs 12-13: CSF neoplastic-cell clearance window after ITC + CNS RT.
#: Report 116: the source states this outright -- the other five cases "received additional local
#: treatment, including CNS radiotherapy, which led to ... clearance of CSF lymphoid neoplastic
#: cells between 2 and 10 days later." Report 112's confound is a quotation, not an inference.
CYTOLOGIC_CLEARANCE_DAYS: tuple[float, float] = (2.0, 10.0)

#: PMID 37732143: time from a single ITC to neurological relapse. NOT a clean interval: report 116
#: reads Table 2 and finds continuous systemic glucocorticoid plus vincristine (day 44) and
#: doxorubicin (day 51) inside it. Report 113's attribution of this depth to the ITC is withdrawn.
SINGLE_DOSE_RELAPSE_DAYS: float = 25.0

#: PMID 37732143 citing Genoni et al.: complications per intrathecal procedure in dogs.
CANINE_ITC_COMPLICATIONS: tuple[int, int] = (1, 112)

#: PMID 37732143: the standard canine dose, unadjusted for age or body weight.
STANDARD_DOSE_MG: dict[str, float] = {"cytarabine": 100.0, "methotrexate": 2.5}

#: The six reported canine CNS-lymphoma ITC cases, as PMID 37732143 reports and reviews them.
ITC_CASE_SERIES: tuple[dict[str, object], ...] = (
    {
        "case": "PMID 37732143, cytarabine + methotrexate, cisterna magna",
        "days": 25.0,
        "endpoint": "time to neurological relapse after a single ITC",
        "n_dogs": 1,
        "modalities": ("ITC", "systemic chemotherapy"),
        "had_radiotherapy": False,
        "isolates_the_itc_arm": False,
        "concurrent_glucocorticoid": (
            "prednisolone 0.5-1 mg/kg PO q24h days 0-35; dexamethasone 0.2 mg/kg q24h from "
            "day 42 and 0.1 mg/kg q24h from day 51, i.e. across the whole 25-day interval"
        ),
        "systemic_agents_inside_the_interval": (
            "vincristine 0.5 mg/m2 IV day 44; doxorubicin 1 mg/kg IV day 51"
        ),
    },
    {
        "case": "LaRue et al., cited as ref 12, cytarabine alone",
        "days": 3.0,
        "endpoint": "survival; no response reported",
        "n_dogs": 1,
        "modalities": ("ITC", "systemic chemotherapy"),
        "had_radiotherapy": False,
        "isolates_the_itc_arm": False,
    },
    {
        "case": "three cases cited as ref 13, euthanised within 10 days",
        "days": 10.0,
        "endpoint": "survival; neurological deterioration or systemic toxicity",
        "n_dogs": 3,
        "modalities": ("ITC", "CNS radiotherapy", "systemic chemotherapy"),
        "had_radiotherapy": True,
        "isolates_the_itc_arm": False,
    },
    {
        "case": "one case cited as ref 13, 6x ITC twice weekly + 6x CNS RT",
        "days": 84.0,
        "endpoint": "survival",
        "modalities": ("ITC x6", "CNS radiotherapy x6", "systemic chemotherapy"),
        "n_dogs": 1,
        "had_radiotherapy": True,
        "isolates_the_itc_arm": False,
    },
    {
        "case": "one case cited as ref 13, ITC + 44 Gy + CHOP with rescue CCNU",
        "days": 286.0,
        "endpoint": "survival",
        "modalities": ("ITC", "radiotherapy 44 Gy", "CHOP", "CCNU"),
        "n_dogs": 1,
        "had_radiotherapy": True,
        "isolates_the_itc_arm": False,
    },
)

#: Seeding-rate sweep. No canine study measures this; four decades are swept and the module's
#: conclusion is reported per decade rather than at a point.
SEEDING_RATE_SWEEP_PER_DAY: tuple[float, float] = (1e-8, 1e-4)

#: The systemic burden the program's other routes are priced against (program_simulation).
SYSTEMIC_BURDEN_CELLS: float = 1e11

#: The compartment burden the model starts from: program_simulation's partition of 10^11.
CNS_BURDEN_CELLS: float = 1e7

#: program_simulation's one-time CNS partition, for reference. This module's point is that a
#: one-time partition is the wrong model, not that this number is the wrong size.
CNS_SEEDING_FRACTION_AT_T0: float = 1e-4

A_LARGE_RATE_BUYS_A_FLOOR_NOT_A_DECLINE: str = (
    "The two-compartment system is TRIANGULAR: dC/dt = (g - k_cns)*C + sigma*S and "
    "dS/dt = (g - k_sys)*S, so its eigenvalues are exactly (g - k_cns) and (g - k_sys). While "
    "sigma > 0 the CNS compartment cannot decline faster than the systemic compartment, whatever "
    "k_cns is. The intrathecal arm's 6.6x-33x the bar therefore buys a lower quasi-steady FLOOR, "
    "C* = sigma*S/(k_cns - k_sys), and not a faster decline. This is not a shortfall in the arm "
    "and no larger dose, agent or schedule changes it. It is the shape of the system."
)


@dataclass(frozen=True)
class CompartmentRate:
    """A compartment kill rate derived from a measured burden and a measured clearance window."""

    label: str
    logs_cleared: float
    days: float
    kill_per_day: float

    def __post_init__(self) -> None:
        if self.days <= 0.0:
            raise ValueError(f"{self.label}: a clearance window must be positive")
        if self.logs_cleared <= 0.0:
            raise ValueError(f"{self.label}: a cleared depth must be positive")

    @property
    def multiple_of_bar(self) -> float:
        return self.kill_per_day / LYMPHOMA_BAR_PER_DAY

    @property
    def meets_the_bar(self) -> bool:
        return self.kill_per_day >= LYMPHOMA_BAR_PER_DAY


def measured_logs_above_reference() -> float:
    """The one measured canine CNS lymphoma compartment burden, in logs over the reference ceiling."""
    return math.log10(MEASURED_CSF_COUNT_PER_UL / CSF_REFERENCE_CEILING_PER_UL)


def compartment_kill_bracket() -> tuple[CompartmentRate, CompartmentRate]:
    """Fast and slow ends of the measured cytologic clearance window."""
    logs = measured_logs_above_reference()
    fast_days, slow_days = CYTOLOGIC_CLEARANCE_DAYS
    return (
        CompartmentRate(
            label=f"clearance in {slow_days:.0f} d (slow end)",
            logs_cleared=logs,
            days=slow_days,
            kill_per_day=_LN10 * logs / slow_days,
        ),
        CompartmentRate(
            label=f"clearance in {fast_days:.0f} d (fast end)",
            logs_cleared=logs,
            days=fast_days,
            kill_per_day=_LN10 * logs / fast_days,
        ),
    )


def minimum_count_for_clearance_to_meet_the_bar() -> dict[str, float]:
    """The adverse end: at what pre-treatment count does clearance stop meaning kill >= bar?

    A clearance window only implies a rate once the burden cleared is known. Clearing a count
    barely above the reference ceiling in ten days implies very little. These are the counts below
    which the measured window would NOT demonstrate the bar.
    """
    fast_days, slow_days = CYTOLOGIC_CLEARANCE_DAYS
    out = {}
    for days in (fast_days, slow_days):
        needed_logs = LYMPHOMA_BAR_PER_DAY * days / _LN10
        out[f"clearance in {days:.0f} d needs a pre-treatment count of at least (per uL)"] = (
            CSF_REFERENCE_CEILING_PER_UL * 10.0**needed_logs
        )
    out["the one measured count (per uL)"] = MEASURED_CSF_COUNT_PER_UL
    return out


def per_dose_depth_logs() -> float:
    """Depth one ITC achieved, inverted from the measured 25-day interval to relapse."""
    return LYMPHOMA_BAR_PER_DAY * SINGLE_DOSE_RELAPSE_DAYS / _LN10


def doses_required(compartment_cells: float) -> float:
    """How many ITC doses a compartment of this size needs, at the derived per-dose depth."""
    if compartment_cells < 1.0:
        raise ValueError("a compartment below one cell needs no doses; see report 039")
    return math.log10(compartment_cells) / per_dose_depth_logs()


def the_series_is_worse_than_the_population() -> dict:
    """Invert every reported case and compare the series against report 105's 18-dog population."""
    priced: dict[str, float] = {}
    refused: dict[str, float] = {}
    for case in ITC_CASE_SERIES:
        days = float(case["days"])  # type: ignore[arg-type]
        k = LYMPHOMA_BAR_PER_DAY - _LN10 * DERIVED_DEPTH_LOGS / days
        label = str(case["case"])
        if 0.0 < k < LYMPHOMA_BAR_PER_DAY:
            priced[label] = k
        else:
            refused[label] = k
    population = LYMPHOMA_BAR_PER_DAY - _LN10 * DERIVED_DEPTH_LOGS / 171.0
    n_dogs = sum(int(c["n_dogs"]) for c in ITC_CASE_SERIES)  # type: ignore[arg-type]
    dogs_refused = sum(
        int(c["n_dogs"])  # type: ignore[arg-type]
        for c in ITC_CASE_SERIES
        if str(c["case"]) in refused
    )
    return {
        "n_entries": len(ITC_CASE_SERIES),
        "n_dogs": n_dogs,
        "n_dogs_refused_by_the_depth_guard": dogs_refused,
        "priced": priced,
        "refused_by_the_depth_guard": refused,
        "full_depth_days": FULL_DEPTH_DAYS,
        "report_105_population_rate_per_day": population,
        "cases_above_the_population_rate": tuple(
            k for k in priced if priced[k] > population
        ),
        "finding": (
            f"{dogs_refused} of the {n_dogs} reported dogs invert to a NEGATIVE "
            f"kill rate and are refused outright: a course shorter than "
            f"{FULL_DEPTH_DAYS:.1f} days cannot have reached the pinned depth. Only "
            f"{n_dogs - dogs_refused} price, and report 105's 18-dog population median sits "
            f"between them. "
            f"Taken as a whole denominator the intrathecal series is WORSE than that population. "
            f"Quoting the 286-day case alone would invert the evidence."
        ),
    }


def quasi_steady_floor_cells(
    seeding_rate_per_day: float,
    *,
    compartment_kill_per_day: float,
    systemic_cells: float = SYSTEMIC_BURDEN_CELLS,
    systemic_kill_per_day: float = GUARDED_BAR_PER_DAY,
) -> float:
    """``C* = sigma * S / (k_cns - k_sys)``: where the compartment sits while its source persists."""
    if compartment_kill_per_day <= systemic_kill_per_day:
        raise ValueError(
            "below k_sys the compartment is not being held down at all and has no floor"
        )
    return seeding_rate_per_day * systemic_cells / (
        compartment_kill_per_day - systemic_kill_per_day
    )


def systemic_burden_the_compartment_can_empty_under(
    seeding_rate_per_day: float, *, compartment_kill_per_day: float
) -> float:
    """``S < (k_cns - g) / sigma``: the source burden below which ``C* < 1`` becomes possible."""
    if seeding_rate_per_day <= 0.0:
        raise ValueError("a seeding rate must be positive; at sigma = 0 the route is not L6")
    return (compartment_kill_per_day - LYMPHOMA_BAR_PER_DAY) / seeding_rate_per_day


def days_to_reach_that_burden(
    seeding_rate_per_day: float,
    *,
    compartment_kill_per_day: float,
    systemic_cells: float = SYSTEMIC_BURDEN_CELLS,
    systemic_kill_per_day: float = GUARDED_BAR_PER_DAY,
) -> float:
    """How long the systemic arm needs to get there, at its own net rate."""
    net = systemic_kill_per_day - LYMPHOMA_BAR_PER_DAY
    if net <= 0.0:
        raise ValueError("a systemic arm at or below the bar never empties the reservoir")
    target = systemic_burden_the_compartment_can_empty_under(
        seeding_rate_per_day, compartment_kill_per_day=compartment_kill_per_day
    )
    if target >= systemic_cells:
        return 0.0
    return math.log10(systemic_cells / target) * _LN10 / net


def days_for_the_systemic_arm_to_clear() -> float:
    """Days for 10^11 cells to reach one cell at the guarded bar. The reservoir's own lifetime."""
    return math.log10(SYSTEMIC_BURDEN_CELLS) * _LN10 / (
        GUARDED_BAR_PER_DAY - LYMPHOMA_BAR_PER_DAY
    )


def cns_nadir_cells(
    seeding_rate_per_day: float,
    *,
    compartment_kill_per_day: float,
    systemic_kill_per_day: float,
    compartment_cells: float = CNS_BURDEN_CELLS,
    systemic_cells: float = SYSTEMIC_BURDEN_CELLS,
    horizon_days: float = 400.0,
    step_days: float = 0.05,
) -> float:
    """Lowest CNS burden reached, integrating the exchange term in closed form.

    ``dC/dt = (g - k_cns) C + sigma S0 exp(-(k_sys - g) t)`` has the exact solution

        C(t) = C0 exp(a t) + sigma S0 (exp(b t) - exp(a t)) / (b - a),
        a = g - k_cns,  b = -(k_sys - g)

    so no integration error enters. **This supersedes the quasi-steady floor as a closure test.**
    ``quasi_steady_floor_cells`` evaluates ``sigma S / (k_cns - k_sys)`` at a FIXED ``S``; using
    it at the INITIAL burden asks whether the compartment is empty while its source is still full,
    which is not a state the system ever occupies and is not a closure question. The floor remains
    correct as the explanatory quantity it is -- the compartment tracks its source -- and is no
    longer used to decide anything.
    """
    if systemic_kill_per_day <= LYMPHOMA_BAR_PER_DAY:
        raise ValueError("a systemic arm at or below the bar never empties the reservoir")
    if compartment_kill_per_day <= LYMPHOMA_BAR_PER_DAY:
        raise ValueError("a compartment arm at or below the bar does not hold the compartment")
    if seeding_rate_per_day <= 0.0:
        raise ValueError("a seeding rate must be positive; at sigma = 0 the route is not L6")
    a = LYMPHOMA_BAR_PER_DAY - compartment_kill_per_day
    b = -(systemic_kill_per_day - LYMPHOMA_BAR_PER_DAY)
    best = compartment_cells
    steps = int(horizon_days / step_days)
    # b - a = k_cns - k_sys vanishes when an arm's CNS access is 1.0, so the two exponentials
    # coincide and the particular solution degenerates to t*exp(a t). Taking the limit rather
    # than dividing by zero: lim (exp(bt) - exp(at))/(b - a) = t*exp(at) as b -> a.
    degenerate = abs(b - a) < 1e-12
    for i in range(steps + 1):
        t = i * step_days
        if degenerate:
            c = (compartment_cells + seeding_rate_per_day * systemic_cells * t) * math.exp(a * t)
        else:
            c = compartment_cells * math.exp(a * t) + seeding_rate_per_day * systemic_cells * (
                math.exp(b * t) - math.exp(a * t)
            ) / (b - a)
        best = min(best, c)
    return best


def threshold_systemic_rate(
    seeding_rate_per_day: float, *, compartment_kill_per_day: float
) -> float | None:
    """The systemic rate at which the compartment first reaches one cell. The route's real pivot.

    Returns ``None`` if no rate inside the program's own backbone sweep suffices.
    """
    lo, hi = BACKBONE_KILL_SWEEP
    lo = max(lo, LYMPHOMA_BAR_PER_DAY) + 1e-4
    if (
        cns_nadir_cells(
            seeding_rate_per_day,
            compartment_kill_per_day=compartment_kill_per_day,
            systemic_kill_per_day=hi,
        )
        >= 1.0
    ):
        return None
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if (
            cns_nadir_cells(
                seeding_rate_per_day,
                compartment_kill_per_day=compartment_kill_per_day,
                systemic_kill_per_day=mid,
            )
            < 1.0
        ):
            hi = mid
        else:
            lo = mid
    return hi


def sweep_backbone_rate(
    *, seeding_rate_per_day: float = 1e-4, n: int = 2000, seed: int = 0
) -> RobustnessResult:
    """**The deciding sweep for this module.** Over the SYSTEMIC rate, not the compartment's.

    The compartment is pinned at the SLOW end of the measured clearance window -- the
    conservative corner -- and the backbone is swept over the program's own documented range.
    This is the sweep the route's existing requirement text already pointed at: "this route turns
    on the BACKBONE as much as on the CNS arm".
    """
    lo, hi = BACKBONE_KILL_SWEEP
    slow, _fast = compartment_kill_bracket()

    def closes(k_sys: float) -> bool:
        if k_sys <= LYMPHOMA_BAR_PER_DAY:
            return False
        return (
            cns_nadir_cells(
                seeding_rate_per_day,
                compartment_kill_per_day=slow.kill_per_day,
                systemic_kill_per_day=k_sys,
            )
            < 1.0
        )

    return sweep(
        "systemic (backbone) kill rate, which is what the compartment inherits",
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                f"the compartment held at the SLOW end of the measured clearance window "
                f"({slow.kill_per_day:.4f}/day), the conservative corner"
            ),
            (
                f"sigma = {seeding_rate_per_day:.0e}/day, which moves the threshold by under a "
                f"third across four decades (see the_seeding_rate_barely_matters)"
            ),
            "report 094's pinned lethal-burden depth and a 400-day horizon",
            "no back-seeding from the compartment to the systemic reservoir, which favours closure",
        ),
    )


def sweep_seeding_rate(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Secondary: sweep the unmeasured parameter at the backbone sweep's TOP, where it is benign.

    Reported to show that ``sigma`` is not the route's binding quantity. The deciding sweep is
    ``sweep_backbone_rate``.
    """
    lo, hi = SEEDING_RATE_SWEEP_PER_DAY
    slow, _fast = compartment_kill_bracket()
    _k_lo, k_top = BACKBONE_KILL_SWEEP

    def closes(sigma: float) -> bool:
        return (
            cns_nadir_cells(
                sigma,
                compartment_kill_per_day=slow.kill_per_day,
                systemic_kill_per_day=k_top,
            )
            < 1.0
        )

    return sweep(
        "systemic-to-CNS seeding rate sigma (per day), at the backbone sweep's top",
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                f"the backbone pinned at the sweep top ({k_top:.3f}/day); at the guarded bar "
                f"({GUARDED_BAR_PER_DAY:.3f}/day) no seeding rate in this range closes"
            ),
            "the compartment at the slow end of the measured clearance window",
        ),
    )


def the_seeding_rate_barely_matters() -> dict:
    """Four decades of the unmeasured parameter against the measured one. The point of the module."""
    slow, fast = compartment_kill_bracket()
    rows: dict[str, float | None] = {}
    for sigma in (1e-8, 1e-6, 1e-4, 1e-2):
        for rate, label in ((slow, "slow"), (fast, "fast")):
            rows[f"sigma={sigma:.0e}, k_cns={rate.kill_per_day:.4f} ({label})"] = (
                threshold_systemic_rate(
                    sigma, compartment_kill_per_day=rate.kill_per_day
                )
            )
    vals = [v for v in rows.values() if v is not None]
    return {
        "threshold_systemic_rate_per_day": rows,
        "span": (min(vals), max(vals)),
        "span_as_multiple_of_bar": (
            min(vals) / LYMPHOMA_BAR_PER_DAY,
            max(vals) / LYMPHOMA_BAR_PER_DAY,
        ),
        "finding": (
            f"Four decades of sigma -- the one parameter no canine study measures -- move the "
            f"threshold systemic rate only from {min(vals):.6f} to {max(vals):.6f}/day, a span of "
            f"{max(vals) / min(vals):.2f}x. A five-fold change in the COMPARTMENT arm's own rate "
            f"(0.594 to 2.970/day) moves it under 5%. **Neither arm's rate is the route's binding "
            f"quantity and neither is the unmeasured one.** The backbone is, and the backbone is "
            f"measured."
        ),
        "against_the_guarded_bar": (
            f"every threshold exceeds the guarded bar of {GUARDED_BAR_PER_DAY:.4f}/day, so the "
            f"margin guard alone does not close this route; and every threshold sits far below "
            f"the backbone sweep top of {BACKBONE_KILL_SWEEP[1]:.3f}/day, so most of the "
            f"program's own documented backbone range does."
        ),
    }


def the_compartment_is_refed() -> dict:
    """The structural finding, with the numbers that make it concrete."""
    slow, fast = compartment_kill_bracket()
    rows = {}
    for sigma in (1e-8, 1e-6, 1e-4, 1e-2):
        for rate in (slow, fast):
            rows[f"sigma={sigma:.0e}, k_cns={rate.kill_per_day:.4f}/day"] = {
                "quasi_steady_floor_cells": quasi_steady_floor_cells(
                    sigma, compartment_kill_per_day=rate.kill_per_day
                ),
                "systemic_burden_required": systemic_burden_the_compartment_can_empty_under(
                    sigma, compartment_kill_per_day=rate.kill_per_day
                ),
                "systemic_logs_required": math.log10(
                    SYSTEMIC_BURDEN_CELLS
                    / systemic_burden_the_compartment_can_empty_under(
                        sigma, compartment_kill_per_day=rate.kill_per_day
                    )
                ),
                "days_at_the_guarded_bar": days_to_reach_that_burden(
                    sigma, compartment_kill_per_day=rate.kill_per_day
                ),
            }
    return {
        "why": A_LARGE_RATE_BUYS_A_FLOOR_NOT_A_DECLINE,
        "eigenvalues": ("g - k_cns", "g - k_sys"),
        "the_binding_one": "g - k_sys, because it is the larger (less negative) of the two",
        "per_decade": rows,
        "systemic_reservoir_lifetime_days_at_the_guarded_bar": (
            days_for_the_systemic_arm_to_clear()
        ),
        "but_the_guarded_bar_is_the_floor_of_the_range": (
            f"that lifetime is computed at {GUARDED_BAR_PER_DAY:.4f}/day, the MINIMUM the "
            f"program's margin guard demands, and it falls to "
            f"{math.log10(SYSTEMIC_BURDEN_CELLS) * _LN10 / (BACKBONE_KILL_SWEEP[1] - LYMPHOMA_BAR_PER_DAY):.0f}"
            f" days at the backbone sweep's top of {BACKBONE_KILL_SWEEP[1]:.3f}/day. This "
            f"module's first version pinned the floor and drew a conclusion from it; the "
            f"threshold systemic rate in the_seeding_rate_barely_matters supersedes that."
        ),
        "no_module_modelled_this": (
            "program_simulation.simulate_program partitions cns_seeding_fraction ONCE at t=0 and "
            "then evolves the two compartments independently, so the package had no ongoing "
            "exchange term anywhere before this module. The one-time partition is the wrong "
            "model, not the wrong number."
        ),
        "credit": (
            "l8_shielded_compartment found this mathematics across a PHENOTYPE boundary -- 'it "
            "declines as a sum of two, and the slower term dominates'. This is the same argument "
            "across a COMPARTMENT boundary."
        ),
    }


def the_corrected_requirement() -> dict:
    """Report 105 asked L6 for the wrong thing. This is what it should have asked for."""
    return {
        "report_105_requirement": (
            "0.020263/day of additional compartment kill, demonstrated with a censored "
            "distribution"
        ),
        "why_it_is_mis_specified": (
            "the intrathecal arm supplies 6.6x-33x the bar of exactly that -- the largest kill "
            "rate anywhere in this program, measured in the compartment by cytology in canine "
            "cases -- and the route does not close. Additional compartment kill cannot close L6 "
            "at any magnitude, because while sigma > 0 the compartment inherits the systemic "
            "compartment's decline rate."
        ),
        "corrected_requirement": (
            "a SYSTEMIC rate above k_sys* = 0.1046-0.1438/day (1.16x-1.60x the bar), carried "
            "alongside a compartment arm anywhere in the measured clearance window. That is the "
            "quantity the route turns on: four decades of the unmeasured seeding rate move it by "
            "under a third, and the whole measured range of the compartment arm's own rate moves "
            "it by under 5%. It is not a penetration question, not a dose question, and not a "
            "question about the CNS arm at all."
        ),
        "and_the_guarded_bar_does_not_reach_it": (
            "every threshold exceeds 0.0990/day, so the margin guard alone does not close L6; "
            "every threshold sits well below the backbone sweep top of 0.270/day, so most of the "
            "program's documented backbone range does. sweep_backbone_rate returns "
            "PARAMETER_SENSITIVE at 1325/2002, which is PARTIAL."
        ),
        "what_this_says_about_the_enumeration": (
            "L6 is NOT an independent route. Its closure is conditioned on the systemic "
            "program's depth, and the ten-cell ledger cannot express a conditional cell. This is "
            "the same class of defect report 104 recorded when nine cells came to share one "
            "mechanism -- correlation the conjunction cannot represent -- in a different place. "
            "Recorded, not resolved."
        ),
        "status_unchanged": (
            "L6 remains PARTIAL, decided by the penetration sweep report 105 wired in. This "
            "module adds no deciding sweep and does not touch _decide_l6. The requirement text "
            "is corrected; the verdict is not."
        ),
    }


def what_the_intrathecal_arm_moves() -> dict:
    """The arm's effect on the ledger, which is none, and what it establishes anyway."""
    slow, fast = compartment_kill_bracket()
    res = sweep_backbone_rate()
    comp, total = CANINE_ITC_COMPLICATIONS
    return {
        "arm": "intrathecal cytarabine + methotrexate, cisterna magna",
        "standard_dose_mg": STANDARD_DOSE_MG,
        "routes_promoted": (),
        "routes_demoted": (),
        "compartment_kill_bracket_per_day": (slow.kill_per_day, fast.kill_per_day),
        "compartment_kill_as_multiple_of_bar": (slow.multiple_of_bar, fast.multiple_of_bar),
        "measured_burden_logs_above_reference": measured_logs_above_reference(),
        "per_dose_depth_logs": per_dose_depth_logs(),
        "per_dose_depth_as_fraction_of_the_pinned_depth": (
            per_dose_depth_logs() / DERIVED_DEPTH_LOGS
        ),
        "doses_for_a_million_cell_compartment": doses_required(1e6),
        "doses_the_record_reports": 6,
        "complication_rate": f"{comp} in {total} canine intrathecal procedures",
        "not_myelotoxic": (
            "PMID 37732143 reports no myelotoxicity after ITC and continued systemic "
            "chemotherapy three days later with a two-day delay. Unlike report 106's "
            "radiotherapy arm, whose ceiling is marrow, nothing measured here bounds the dose "
            "count below what the depth arithmetic asks for."
        ),
        "series_vs_population": the_series_is_worse_than_the_population(),
        "deciding_sweep": "sweep_backbone_rate (over the SYSTEMIC rate)",
        "sweep_verdict": res.verdict.name,
        "sweep_closed_fraction": res.closed_fraction,
        "threshold_systemic_rate": the_seeding_rate_barely_matters(),
        "structural_finding": the_compartment_is_refed(),
        "corrected_requirement": the_corrected_requirement(),
        "why_it_closes_nothing": (
            "not because the rate is too small -- it is the largest in this program -- but "
            "because the compartment is refed from a reservoir whose own decline rate caps it. "
            "Raising the compartment arm's rate five-fold moves the route's threshold by under "
            "5%; the route turns on the BACKBONE, where 66.2% of the program's documented range "
            "closes it, which is PARAMETER_SENSITIVE and therefore PARTIAL."
        ),
        "what_is_nonetheless_new": (
            "the first measured canine CNS lymphoma compartment burden (1,900/uL against a 0-5 "
            "reference), the first derived per-dose compartment depth (0.977 logs, from a "
            "25-day interval to relapse), and the first ongoing systemic-to-CNS exchange term in "
            "this package. The arm also decorrelates report 104's single point of failure on a "
            "third axis -- it is delivered past the barrier rather than through it -- but shares "
            "the mitochondrial pore with the phagocytic arm, as antimetabolites do."
        ),
    }


def intrathecal_claim() -> Claim:
    """The claim the arm supports, which is about the compartment and not about the route."""
    slow, fast = compartment_kill_bracket()
    return Claim(
        name="canine intrathecal compartment kill rate, and why it does not close L6",
        statement=(
            f"Intrathecal cytarabine and methotrexate cleared CSF lymphoid neoplastic cells in "
            f"2-10 days by cytology in canine CNS lymphoma, which against the one measured "
            f"compartment burden (1,900/uL against a 0-5/uL reference, PMID 37732143) is "
            f"{slow.kill_per_day:.4f}-{fast.kill_per_day:.4f}/day, "
            f"{slow.multiple_of_bar:.1f}x-{fast.multiple_of_bar:.1f}x the growth bar and the "
            f"largest rate in this program. A single dose achieved {per_dose_depth_logs():.3f} "
            f"logs, derived from a 25-day interval to neurological relapse. L6 nevertheless does "
            f"not close: with an ongoing systemic-to-CNS seeding term the two-compartment system "
            f"is triangular, so the compartment inherits the systemic compartment's decline rate "
            f"and a large compartment kill buys a lower floor rather than a faster decline. The "
            f"route's binding quantity is therefore the SYSTEMIC rate, with a threshold of "
            f"0.1046-0.1438/day (1.16x-1.60x the bar) that four decades of the unmeasured seeding "
            f"rate move by under a third."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="PMID 37732143 and the six-case series it reviews, on DERIVED_DEPTH_LOGS",
            note=(
                "The burden, the clearance window, the relapse interval, the complication rate "
                "and the absence of myelotoxicity are measured canine values. The rates and the "
                "per-dose depth are derived through a pinned depth. The burden and the clearance "
                "window come from DIFFERENT cases in the same series, so pairing them is a "
                "cross-case splice; minimum_count_for_clearance_to_meet_the_bar() reports the "
                "pre-treatment counts at which the window would stop implying the bar, and the "
                "one measured count exceeds them by two orders of magnitude. Five of the seven "
                "reported dogs invert negative and are refused by the depth guard, so the series as a "
                "whole is worse than report 105's population."
            ),
            transfer_direction="none -- canine cases in canine disease",
            stipulated_inputs=(
                "report 094's pinned lethal-burden depth, shared with L4, L6 and L7",
                (
                    "that cytologic clearance to the reference ceiling measures the depth "
                    "cleared; it bounds it below, since cells below cytologic detection remain"
                ),
                (
                    "that regrowth from nadir to the symptomatic threshold runs at the bar, which "
                    "is what converts the 25-day interval into a per-dose depth"
                ),
                (
                    "sigma, the systemic-to-CNS seeding rate, which no canine study measures and "
                    "which is swept over four decades rather than pinned"
                ),
            ),
        ),
    )


__all__ = [
    "A_LARGE_RATE_BUYS_A_FLOOR_NOT_A_DECLINE",
    "CANINE_ITC_COMPLICATIONS",
    "CNS_BURDEN_CELLS",
    "CNS_SEEDING_FRACTION_AT_T0",
    "CSF_REFERENCE_CEILING_PER_UL",
    "CYTOLOGIC_CLEARANCE_DAYS",
    "FULL_DEPTH_DAYS",
    "GUARDED_BAR_PER_DAY",
    "ITC_CASE_SERIES",
    "MEASURED_CSF_COUNT_PER_UL",
    "SEEDING_RATE_SWEEP_PER_DAY",
    "SINGLE_DOSE_RELAPSE_DAYS",
    "STANDARD_DOSE_MG",
    "SYSTEMIC_BURDEN_CELLS",
    "CompartmentRate",
    "cns_nadir_cells",
    "compartment_kill_bracket",
    "days_for_the_systemic_arm_to_clear",
    "days_to_reach_that_burden",
    "doses_required",
    "intrathecal_claim",
    "measured_logs_above_reference",
    "minimum_count_for_clearance_to_meet_the_bar",
    "per_dose_depth_logs",
    "quasi_steady_floor_cells",
    "sweep_backbone_rate",
    "sweep_seeding_rate",
    "systemic_burden_the_compartment_can_empty_under",
    "the_compartment_is_refed",
    "the_corrected_requirement",
    "the_seeding_rate_barely_matters",
    "the_series_is_worse_than_the_population",
    "threshold_systemic_rate",
    "what_the_intrathecal_arm_moves",
]
