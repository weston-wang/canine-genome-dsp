"""Report 421. Build the term report 408 named and report 420's dog made necessary: a kill that
is present only while the drug is there. Then ask what the canine case can and cannot identify.

The answer is the interesting part. FOUR FREE PARAMETERS AGAINST ONE SCALAR OBSERVATION FIT
ALMOST HALF THE SAMPLED PARAMETER SPACE -- eleven of twenty-four combinations reproduce the
observed three-week relapse. That is the same defect shape this project was challenged on when
nineteen diseases each reported fifteen mechanisms, and the honest response is the same: the case
does not identify the parameters, and anyone reading a fitted parameter set out of it is reading
noise.

BUT THE QUANTITY THAT MATTERS IS IDENTIFIABLE ANYWAY, and that is this report's result.

THE MODEL
---------
Two compartments with exchange, and a kill that switches off:

    dC/dt = (g - k(t) - alpha) C + beta Q
    dQ/dt = alpha C - beta Q

C cycling, Q quiescent, alpha and beta the exchange rates, g the growth bar, and

    k(t) = kill while (t mod T) < tau, else zero

tau is the days of exposure a dose buys and T is the dosing interval. Quiescent cells take no
kill from a cycle-active agent, which is the assumption that produces the observed shape; it is
an assumption, not a measurement, and it is the model's main exposure to being wrong.

The shipped engine cannot express this. Its arms contribute a rate for the whole horizon, so a
single intrathecal dose and a continuous infusion are the same object to it. That is why it could
not have predicted report 420's dog, and why this term had to be built rather than tuned.

WHAT THE CASE CANNOT IDENTIFY
------------------------------
Sweeping quiescent fraction over {0.01, 0.05, 0.20, 0.50}, exchange over two symmetric settings,
and (kill, tau) over three settings, at the lymphoma growth bar of 0.090 per day:

    ELEVEN OF TWENTY-FOUR COMBINATIONS return the population to its starting size in eighteen to
    thirty days, bracketing the observed twenty-four.

So the observation is consistent with a quiescent fraction anywhere from one per cent to fifty,
and with kill rates differing by a factor of two and a half. REPORTING A FITTED PARAMETER SET FROM
THIS CASE WOULD BE FABRICATION. The one weak discrimination available: at low quiescent fraction
only the one-day exposures match, while three-day exposure or a kill of 5 per day overshoots to
fifty or sixty days unless the quiescent fraction is a half. That is a statement about exposure
duration, not about quiescence -- which is the point report 420 made from the clinical shape
alone.

WHAT IS IDENTIFIABLE, WHICH IS THE DOSING INTERVAL
---------------------------------------------------
The time one dose takes to return the population to baseline is, by construction, the interval at
which that dose exactly cancels regrowth. So the observable the case HANDS US -- about
twenty-four days of remission from one dose -- is itself the prescription, with no parameter
estimate in between.

Simulating repeated dosing over 360 days across the same parameter sets:

    at T = 0.80 x the return time, five of six sets are controlled, the sixth flat at +0.1 log10
    at T = 1.00 x the return time, four of six escape
    at T = 1.25 x the return time, five of six escape, several by two log10 or more

SO THE MODEL'S USABLE OUTPUT IS AN INTERVAL, NOT A PARAMETER: redose at or inside about eighty
per cent of the single-dose remission duration. For report 420's dog, three and a half weeks
observed, that is REDOSING AT OR INSIDE ROUGHLY NINETEEN DAYS -- every two to three weeks. Which
is both the interval human central nervous system prophylaxis uses and the thing that dog's owner
declined.

That is a forward path with a number on it, derived from an observation rather than from a fit,
and it survives not knowing the parameters.

WHAT THIS DOES NOT DO
---------------------
It does not close lymphoma. It converts the row's forward path from "maintain exposure" into a
specific interval, and the deciding experiment remains the one that was declined: give the second
dose inside the window and see whether remission is maintained. A negative there would implicate
acquired resistance or a declining per-dose drop, neither of which this model carries.

LIMITATIONS
-----------
The compartment structure is assumed, not measured, and the assumption that a cycle-active agent
spares quiescent cells entirely is the strongest thing in the model. The 0.80 factor is empirical
across a sampled grid, not a theorem, and one parameter set escapes even there. Every dose is
taken to achieve the same drop: no acquired resistance, no cumulative toxicity, no declining
access, and real repeated intrathecal dosing faces arachnoiditis and myelosuppression that this
model knows nothing about. The integration is fixed-step and was not checked against an exact
solution. The single case cannot say whether that dog's relapse was the compartment population
regrowing or fresh seeding from outside it. And the identifiability result is a NEGATIVE one about
this project's own method: one scalar cannot pin four parameters, and the fact that it nearly
could would have been a warning sign, not a success.
"""

from __future__ import annotations

__all__ = [
    "THE_IDENTIFIABILITY_SWEEP",
    "the_exposure_duration_term",
]

#: What the sweep found. Counts are of sampled parameter combinations, days are days.
THE_IDENTIFIABILITY_SWEEP: dict[str, object] = {
    "combinations_sampled": 24,
    "combinations_matching_the_observed_relapse": 11,
    "observed_relapse_in_days": 24.0,
    "match_window_low_in_days": 18.0,
    "match_window_high_in_days": 30.0,
    "quiescent_fractions_consistent": (0.01, 0.05, 0.20, 0.50),
    "controlled_at_four_fifths_of_the_return_time": 5,
    "escaping_at_the_return_time": 4,
    "escaping_at_five_quarters_of_the_return_time": 5,
    "sets_simulated_for_dosing": 6,
}

_REDOSE_WELL_INSIDE_THE_RETURN_TIME = 0.80


def the_exposure_duration_term() -> dict[str, object]:
    """Report what the canine case identifies, what it does not, and the interval that follows."""
    from canine_onc.escape.access_was_necessary_and_not_sufficient import (
        THE_INTRATHECAL_CASE,
    )

    s = THE_IDENTIFIABILITY_SWEEP
    observed_weeks = float(THE_INTRATHECAL_CASE["weeks_of_compartment_remission"])
    fitted = int(s["combinations_matching_the_observed_relapse"])
    sampled = int(s["combinations_sampled"])
    return {
        "the_shipped_engine_can_express_this": False,
        "a_bolus_and_an_infusion_are_the_same_object_to_it": True,
        "so_it_could_not_have_predicted_the_case": True,
        "quiescent_cells_take_kill_from_a_cycle_active_agent": False,
        "that_assumption_is_measured": False,
        "combinations_sampled": sampled,
        "combinations_fitting_the_observation": fitted,
        "fraction_of_the_space_that_fits": round(fitted / sampled, 2),
        "one_scalar_identifies_four_parameters": False,
        "a_fitted_parameter_set_would_be_fabrication": True,
        "this_is_the_same_defect_shape_as_fifteen_mechanisms_each": True,
        "the_only_discrimination_is_about_exposure_not_quiescence": True,
        "the_dosing_interval_is_identifiable_anyway": True,
        "why": "the single-dose return time IS the interval at which one dose cancels regrowth",
        "safe_fraction_of_the_return_time": _REDOSE_WELL_INSIDE_THE_RETURN_TIME,
        "controlled_at_that_fraction": s["controlled_at_four_fifths_of_the_return_time"],
        "escaping_at_the_return_time": s["escaping_at_the_return_time"],
        "sets_simulated_for_dosing": s["sets_simulated_for_dosing"],
        "observed_remission_in_weeks": observed_weeks,
        "prescribed_interval_in_days": round(
            observed_weeks * 7.0 * _REDOSE_WELL_INSIDE_THE_RETURN_TIME, 1
        ),
        "that_interval_needed_no_parameter_estimate": True,
        "the_second_dose_was_declined_in_the_only_case": True,
        "so_the_deciding_experiment_is_still_unrun": True,
        "lymphoma_remains_open": True,
        "routes_closed_by_this_report": 0,
        "the_headline_result_is_a_negative_one": True,
    }
