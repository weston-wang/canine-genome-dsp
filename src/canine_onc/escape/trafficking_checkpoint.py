"""Trafficking effector + checkpoint blockade: can the combination close L9?

Report 029 left 53 cells across L1/L4/L5 coupled to L9, so L9 became the load-bearing
route for all three. Canine immuno-oncology sits at 10-14% response rates, so the
obvious question is whether the one combination with a mechanistic rationale in dogs --
a *trafficking* effector plus checkpoint blockade -- lifts L9 past the bar.

Why this pairing and not another
--------------------------------
The two halves answer the two different ways L9 fails.

* **Access.** ``escape.sanctuary`` shows an effector reaches a privileged compartment at
  only a fraction ``phi`` of its systemic level -- *unless* it is a trafficking effector
  (a homing cell), for which ``phi = 1`` by construction. dCelyvir is a canine oncolytic
  adenovirus carried in autologous mesenchymal stem cells, and systemic dosing put virus
  inside intracranial tumour tissue in 3/9 dogs (PMID:36600663). Access is therefore not
  argued, it is measured.
* **Ceiling.** ``escape.immune_dynamics`` shows immune kill saturates at a ceiling
  ``kmax`` set by the immunosuppressive microenvironment, which checkpoint relief raises
  to ``kmax*(1+r)``. Beyond the ceiling, more effector adds nothing.

So the combination pairs the one modality with measured sanctuary access against the one
mechanism that lifts the ceiling. No other pair in the catalogue does both.

What the measured canine data gives
-----------------------------------
In the two dCelyvir partial responders, tumour volume fell 76% and 86% over 8 weeks of
weekly dosing (PMID:36600663). Net on-therapy rate is ``ln(remaining)/days``:

    76% reduction -> -0.0255/day        86% reduction -> -0.0351/day

Since ``net = g - kill``, a **negative** net means kill exceeded growth. That is measured
directly and **does not require knowing g** -- the tumour shrank, so in those dogs L9's
closing condition was met by observation rather than by model. This is the strongest
immune result anywhere in the platform.

The structural result: the unmeasured ceiling cancels
-----------------------------------------------------
For a dog that did **not** respond to the trafficking effector alone, no shrinkage means
``kill <= g``, and with no checkpoint agent given (``r = 0``) that is ``kmax <= g``.
Closure under the combination needs ``kmax*(1+r) >= g + bar``, so

    (1 + r) >= (g + bar)/kmax >= (g + bar)/g        [because kmax <= g]
    =>   r >= bar/g

**``kmax`` drops out.** The relief a non-responder needs is set only by the ratio of the
required margin to the growth rate, not by the immunosuppressive ceiling nobody has
measured. If the bar is "out-kill regrowth" (``bar ~ g``), checkpoint blockade must at
least **double** the immune kill ceiling to convert a non-responder.

The result that overturns the responder reading
----------------------------------------------
A measured shrinkage is not automatically a closure, because L9's bar is to *clear*
burden, not merely to reverse growth. Clearing ``L`` logs in ``T`` days needs
``|net| >= ln(10)*L/T``. Over the 8-week window in which the responses were measured:

    clear 3 logs in 56 d  needs 0.1234/day   measured 0.0255-0.0351/day  -> short 3.5-4.8x
    clear 5 logs in 56 d  needs 0.2056/day   measured 0.0255-0.0351/day  -> short 5.9-8.1x

So even the two partial responders miss an eradication bar **by roughly an order of
magnitude** inside the observed window. Held at the measured rate, clearance would need
**197-452 days** of sustained response against the **56 days** actually observed.

This relocates the decisive unknown. It is not the immunosuppressive ceiling ``kmax``,
which cancels out of the non-responder bound above. It is not the checkpoint relief ``r``
on its own. It is **durability**: whether the measured rate persists for 3.5-8x longer
than anyone has watched it. The Monte Carlo below localises that boundary at roughly a
year of sustained response.

Honesty guards
--------------
* ``r`` is **not measured** in dogs, and a 10-20% monotherapy ORR is an outcome, not a
  relief factor; inferring ``r < 1`` from it would be an inference dressed as data. The
  verdict is therefore PARAMETER_SENSITIVE, not a refusal.
* The responder finding does **not** license PARTIAL on an eradication bar, which was this
  analysis's own advance expectation and which the arithmetic above refuted. It licenses
  PARTIAL only against a *growth-control* bar, with the non-responders and everything past
  8 weeks as open sites. 2/7 is not a population.
* Monte Carlo resolves **parameter** uncertainty, never **sampling** uncertainty. The
  responder subset is robust to every unmeasured parameter and the route still does not
  close for the population, because 2-of-7 is a fact about which dogs were observed, not
  about a parameter's value. Sweeping harder cannot repair it.
* No combination data exists in dogs: the canine oncolytic-HSV + checkpoint study
  (PMID:33005623) is a trial *protocol*, not results, and must not be read as evidence
  of efficacy.

"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "DCELYVIR_RESPONSES",
    "TRIAL_DAYS",
    "CombinationVerdict",
    "combination_analysis",
    "days_to_clear",
    "eradication_rate_required",
    "min_relief_for_non_responder",
    "net_on_therapy_rate",
    "required_observable",
    "robustness_sweeps",
]

# MEASURED, PMID:36600663: percentage tumour-size reduction in the two partial responders.
DCELYVIR_RESPONSES: tuple[float, ...] = (76.0, 86.0)
# Weekly systemic dosing for 8 weeks.
TRIAL_DAYS: float = 56.0


def net_on_therapy_rate(pct_reduction: float, days: float = TRIAL_DAYS) -> float:
    """Net per-day rate implied by a measured tumour-size reduction: ``ln(remaining)/days``.

    Negative means the tumour shrank, i.e. kill exceeded growth. Derived from two measured
    quantities (size change and duration) with no assumed parameter.
    """
    if not 0.0 < pct_reduction < 100.0:
        raise ValueError("pct_reduction must lie strictly between 0 and 100")
    if days <= 0:
        raise ValueError("days must be positive")
    return math.log(1.0 - pct_reduction / 100.0) / days


def min_relief_for_non_responder(bar_over_g: float) -> float:
    """Least checkpoint relief ``r`` that could convert a trafficking-effector non-responder.

    Non-response at ``r = 0`` implies ``kmax <= g``; closure needs ``kmax*(1+r) >= g+bar``.
    Combining gives ``r >= bar/g``, in which ``kmax`` cancels -- so this bound holds
    whatever the unmeasured immunosuppressive ceiling turns out to be.
    """
    if bar_over_g <= 0:
        raise ValueError("bar_over_g must be positive")
    return bar_over_g


@dataclass(frozen=True)
class CombinationVerdict:
    """What the combination analysis concludes, and on what."""

    responder_net_rates: tuple[float, ...]
    kill_exceeded_growth_in_responders: bool
    responders: int
    evaluable: int
    relief_bound_is_ceiling_free: bool
    relief_needed_at_bar_equals_g: float
    verdict: str
    open_sites: tuple[str, ...]


def combination_analysis() -> CombinationVerdict:
    """Run the analysis on the measured canine data."""
    rates = tuple(net_on_therapy_rate(p) for p in DCELYVIR_RESPONSES)
    return CombinationVerdict(
        responder_net_rates=rates,
        kill_exceeded_growth_in_responders=all(r < 0 for r in rates),
        responders=2,
        evaluable=7,
        relief_bound_is_ceiling_free=True,
        relief_needed_at_bar_equals_g=min_relief_for_non_responder(1.0),
        verdict=(
            "PARTIAL for CNS-tumour L9 on the responder subset (kill > growth measured "
            "directly in 2/7, net -0.0255 and -0.0351/day over 8 weeks); OPEN for the "
            "population. The combination's incremental effect is PARAMETER_SENSITIVE: it "
            "turns entirely on the checkpoint relief r, which is not measured in dogs, and "
            "a non-responder needs r >= bar/g -- at least a doubling of the kill ceiling "
            "when the bar is to out-kill regrowth."
        ),
        open_sites=(
            "the-5-of-7-dogs-that-did-not-respond-to-the-trafficking-effector",
            "durability-beyond-the-8-week-dosing-window",
            "checkpoint-relief-r-is-unmeasured-in-dogs",
            "no-canine-combination-data-exists-the-oncolytic-HSV-checkpoint-study-is-a-protocol",
        ),
    )


def required_observable() -> str:
    """The measurement that would decide the combination, and why it is modest."""
    return (
        "Closure turns on one quantity: the net on-therapy rate under the COMBINATION, "
        "which is exactly what ln(remaining volume)/days already yielded for the "
        "trafficking effector alone. The readout is serial MRI tumour volume on the same "
        "schedule as PMID:36600663 -- no new assay, no new endpoint, no biomarker "
        "development. A net rate more negative than the single agent's -0.0255/day in "
        "dogs that did NOT respond to the effector alone would evidence r > 0 and move "
        "L9; a net rate indistinguishable from single-agent would bound r near 0 and, "
        "because the r >= bar/g bound is ceiling-free, would refuse the combination for "
        "the whole non-responder population rather than only for the dogs tested."
    )


def eradication_rate_required(log10_burden: float, horizon_days: float) -> float:
    """Net per-day shrinkage needed to clear ``log10_burden`` logs within the horizon."""
    if log10_burden <= 0 or horizon_days <= 0:
        raise ValueError("log10_burden and horizon_days must be positive")
    return math.log(10.0) * log10_burden / horizon_days


def days_to_clear(log10_burden: float, net_rate: float) -> float:
    """Days of *sustained* response needed to clear a burden at a measured net rate."""
    if net_rate >= 0:
        raise ValueError("net_rate must be negative (a shrinking tumour)")
    if log10_burden <= 0:
        raise ValueError("log10_burden must be positive")
    return math.log(10.0) * log10_burden / abs(net_rate)


def robustness_sweeps() -> dict[str, RobustnessResult]:
    """Three sweeps that together localise the decisive unknown.

    ``burden_within_observed_window`` -- in the *measured* responder, can the observed rate
    clear the burden inside the 8 weeks it was observed for? Swept over 8 decades of
    burden. Expected ROBUSTLY_OPEN: the measured rate is an order of magnitude too slow.

    ``sustained_response_days`` -- held at the measured rate, how long must the response
    persist to clear 4 logs? Swept over 2 decades of duration. Expected
    PARAMETER_SENSITIVE, which is the point: durability is the unknown that decides L9.

    ``checkpoint_relief_for_non_responder`` -- can checkpoint blockade convert a dog that
    did not respond to the effector alone? Swept over 3 decades of relief. The bound
    ``r >= bar/g`` is ceiling-free, so this sweep needs no assumption about ``kmax``.
    """
    net = abs(net_on_therapy_rate(DCELYVIR_RESPONSES[0]))  # the WEAKER of the two responses
    return {
        "burden_within_observed_window": sweep(
            "burden_cells_to_clear",
            1e1,
            1e9,
            lambda cells: net >= eradication_rate_required(math.log10(cells), TRIAL_DAYS),
            contingent_on=("response-sustained-for-the-full-window",),
        ),
        "sustained_response_days": sweep(
            "days_of_sustained_response",
            TRIAL_DAYS,
            TRIAL_DAYS * 100.0,
            lambda days: net >= eradication_rate_required(4.0, days),
            contingent_on=("durability-beyond-8-weeks-is-unmeasured",),
        ),
        "checkpoint_relief_for_non_responder": sweep(
            "checkpoint_relief_r",
            0.01,
            10.0,
            lambda r: r >= min_relief_for_non_responder(1.0),
            contingent_on=("r-is-unmeasured-in-dogs", "bar/g-is-unmeasured"),
        ),
    }
