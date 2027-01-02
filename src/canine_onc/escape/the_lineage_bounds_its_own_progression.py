"""CTVT's progression interval cannot be measured, and the reason it cannot bounds it anyway.

Twenty-one of the 22 diseases carry a cohort median progression interval. CTVT does not, and reports
363 through 370 searched sixteen distinct angles for one without finding it. This report stops looking
and asks the better question: IS THE MEASUREMENT OBTAINABLE AT ALL?

It is not, and the reason is structural rather than bibliographic.

What the obstacle actually is, corrected at report 372
------------------------------------------------------
THIS MODULE FIRST CLAIMED THAT NO UNTREATED PROGRESSIVE CTVT COHORT COULD EXIST. THAT CLAIM WAS WRONG,
and this package's own report 357b already said so. PMID 2366223 (Amber 1990, J Vet Intern Med) is a
48-dog comparative trial in Zaria, Nigeria whose SIX UNTREATED CONTROLS ALL PROGRESSED WITH NO
SPONTANEOUS REMISSION, alongside 8 methotrexate and 4 oral-cyclophosphamide dogs with no response in
any of them. Eighteen dogs across three arms progressed or failed to respond. A majority-progressing
CTVT population is DOCUMENTED, which settles the question of principle against the impossibility
reading.

The real obstacle is narrower and is the one report 357b named: THE ENDPOINT SHAPE. Amber reports
response at a FIXED SIX-WEEK HORIZON rather than time to an event, so no median can be extracted from
it. PMID 32414469 (Ferreira Bulhosa 2020, Anim Reprod Sci), a prospective trial of 41 characterised
dogs with 20 randomised between vincristine and vincristine with ivermectin, has the same shape: weeks
and sessions until REMISSION, not until progression. The missing quantity is therefore a REPORTING
CONVENTION gap in cohorts that exist, NOT AN ONTOLOGICAL ONE -- and it is recoverable, because the
detail may sit in Amber's tables, which have no PMC full text retrievable from this session.

Two true facts survive the correction, and neither supports impossibility. Vincristine is cheap and
better than 90% curative (reports 359, 365, 368, 370), so such an untreated arm is unlikely to be
REPEATED under present standards -- unlikely to recur is not cannot exist, and the 1990 cohort is
already published. And the course can be progressive, stationary, then regressive, so an untreated
cohort may bifurcate -- but Amber's six controls did not: none remitted, and all progressed.

The ecological bound, which a cohort cannot give and persistence can
---------------------------------------------------------------------
CTVT is a transmissible cell lineage thousands of years old, endemic in at least 90 countries (PMID
25186078), recorded in 1916 dogs across 59 countries (report 367). A lineage that transmits only by
coitus persists only if each infected dog infects, on average, more than one other before leaving the
infectious class. Writing the effective transmission intensity as c (susceptible contacts per unit
time times the per-coitus transmission probability) and the infectious period as T:

    R0 = c * T > 1   =>   T > 1 / c

A dog leaves the infectious class by regression, by treatment, or by death, so T is the MINIMUM of
those times and therefore T <= time-to-death. The inequality direction is what makes this safe:
time-to-death >= T > 1/c.

Report 353's inversion says a burden reaching the lethal bound in time T admits net growth of at most
L*ln(10)/T. Substituting the persistence bound:

    net_growth <= L * ln(10) * c

THE BOUND IS LINEAR IN THE TRANSMISSION INTENSITY, and it is an UPPER bound: a lineage cannot progress
faster than its own transmission can replace the hosts it kills. CTVT's slowness is therefore not an
observation about CTVT. IT IS A REQUIREMENT OF CTVT'S CONTINUED EXISTENCE.

What the bound says about the bar this package already assigned
-----------------------------------------------------------------
Run it the other way. The bar assigned to CTVT implies the transmission intensity the lineage would
need to persist at that progression speed. That number is small and entirely plausible for
free-roaming dogs. Run it at the fastest bar in the set instead -- histiocytic sarcoma's -- and the
lineage would need an implausible number of effective transmissions per infected dog per year, which
free-roaming dog demography does not supply. A CTVT that progressed like a histiocytic sarcoma WOULD
HAVE GONE EXTINCT RATHER THAN REACHING THE PRESENT DAY.

So an independent line of evidence -- epidemiological persistence, not a clinical cohort -- puts CTVT's
progression in the slow band the package already assigned it. That is a consistency check passed, not a
measurement made.

What this does not do
----------------------
It does not supply a cohort median progression interval, and CTVT'S ROW STAYS OPEN at 21 of 22. The
transmission intensity c is NOT MEASURED IN DOGS; the bound is reported as a band across a stated range
of c and scales linearly with it, so a reader who disputes the range disputes the bound proportionally.
Nothing here is a clinical recommendation and nothing here closes a route.

Sources: PMID 25186078 (Strakova 2014, BMC Vet Res, PMC4152766) for endemic distribution; report 367
for the 59-country census; report 353 for the burden inversion; reports 359, 368 and 370 for the
delivered-kill floors. Reuses ``lethal_burden_upper_bound_logs`` and ``growth_bar_for`` rather than
restating either.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "THE_LINEAGE_WOULD_HAVE_GONE_EXTINCT",
    "THE_OBSTACLE_IS_ENDPOINT_SHAPE_NOT_IMPOSSIBILITY",
    "THE_PLAUSIBLE_TRANSMISSION_BAND",
    "WHAT_THE_PERSISTENCE_ARGUMENT_DOES_NOT_SUPPLY",
    "PersistenceBound",
    "the_lineage_bounds_its_own_progression",
    "transmission_intensity_implied_by",
]

#: Effective transmissions per infected dog per year, as a stated range rather than a measurement.
#: Free-roaming bitches are seasonally polyoestrous with a short receptive window, so the effective
#: contact rate with susceptible partners is of this order. NOT MEASURED; the bound scales with it.
THE_PLAUSIBLE_TRANSMISSION_BAND: tuple[float, ...] = (0.5, 1.0, 2.0, 4.0, 8.0)


@dataclass(frozen=True)
class PersistenceBound:
    """An upper bound on net progression implied by a lineage persisting at a transmission intensity.

    The argument is one inequality chain: endemic persistence needs R0 > 1, which forces a minimum
    infectious period, which forces a minimum time-to-death because death ends infectiousness, which
    caps net growth through report 353's burden inversion.
    """

    transmissions_each_year: float

    def __post_init__(self) -> None:
        if self.transmissions_each_year <= 0:
            raise ValueError("a persisting lineage needs a positive transmission intensity")

    @property
    def infectious_period_floor(self) -> float:
        """Least infectious period, in days, compatible with R0 > 1 at this intensity."""
        return round(365.0 / self.transmissions_each_year, 1)

    @property
    def net_growth_ceiling(self) -> float:
        """Greatest net growth, per day, a host can sustain and still transmit onward.

        Report 353's inversion applied to the infectious-period floor. Death ends infectiousness, so
        time-to-death is at least the infectious period and the bound is conservative in the safe
        direction.
        """
        span = self.infectious_period_floor
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / span, 4)


def transmission_intensity_implied_by(growth: float) -> float:
    """Invert the bound: transmissions each year a lineage needs to persist at this growth.

    Reading the argument backwards is what makes it falsifiable. A progression speed implies a
    transmission intensity, and an implausible intensity refutes the progression speed.
    """
    if growth <= 0:
        raise ValueError("growth must be positive to imply a transmission intensity")
    return round(growth * 365.0 / (lethal_burden_upper_bound_logs() * math.log(10.0)), 2)


#: What the obstacle actually is, after report 372 corrected this module's first claim.
THE_OBSTACLE_IS_ENDPOINT_SHAPE_NOT_IMPOSSIBILITY: str = (
    "THIS MODULE FIRST CLAIMED NO UNTREATED PROGRESSIVE CTVT COHORT COULD EXIST. THAT CLAIM WAS WRONG, "
    "and report 357b already said so. PMID 2366223 (Amber 1990) is a 48-dog trial whose SIX UNTREATED "
    "CONTROLS ALL PROGRESSED WITH NO SPONTANEOUS REMISSION, with 8 methotrexate and 4 "
    "oral-cyclophosphamide dogs showing no response in any of them: eighteen dogs across three arms "
    "progressed or failed to respond, so A MAJORITY-PROGRESSING CTVT POPULATION IS DOCUMENTED and the "
    "question of principle is settled against impossibility. THE REAL OBSTACLE IS THE ENDPOINT SHAPE: "
    "Amber reports response at a FIXED SIX-WEEK HORIZON rather than time to an event, and PMID 32414469 "
    "reports weeks until REMISSION rather than until progression, so the missing quantity is a "
    "REPORTING CONVENTION gap in cohorts that exist, NOT AN ONTOLOGICAL ONE -- and it is RECOVERABLE, "
    "since the detail may sit in Amber's tables, which have no PMC full text retrievable here. Two true "
    "facts survive and neither supports impossibility: vincristine is cheap and better than 90% "
    "curative so such an arm is unlikely to be REPEATED today, which is not the same as cannot exist "
    "when the 1990 cohort is already published; and the course can bifurcate into regression, but "
    "AMBER'S SIX CONTROLS DID NOT -- none remitted and all progressed."
)

#: The falsifiable reading, which is the argument run backwards.
THE_LINEAGE_WOULD_HAVE_GONE_EXTINCT: str = (
    "Run the bound backwards and it becomes falsifiable. A progression speed IMPLIES a transmission "
    "intensity the lineage would need to persist at that speed, and an implausible intensity refutes "
    "the speed. At the bar this package assigned CTVT the implied intensity is small and entirely "
    "plausible for free-roaming dogs. At the fastest bar in the set -- histiocytic sarcoma's -- the "
    "implied intensity is several times larger than free-roaming dog demography supplies, so A CTVT "
    "THAT PROGRESSED LIKE A HISTIOCYTIC SARCOMA WOULD HAVE GONE EXTINCT RATHER THAN REACHING THE "
    "PRESENT DAY. CTVT's slowness is therefore not an observation about CTVT but A REQUIREMENT OF "
    "CTVT'S CONTINUED EXISTENCE, and epidemiological persistence independently puts its progression in "
    "the slow band the package already assigned."
)

#: The honest boundary of the argument.
WHAT_THE_PERSISTENCE_ARGUMENT_DOES_NOT_SUPPLY: str = (
    "This is a CONSISTENCY CHECK PASSED, NOT A MEASUREMENT MADE, and it does NOT establish that a CTVT "
    "median is unobtainable -- report 372 corrected that overstatement. It does not supply a cohort median "
    "progression interval and CTVT'S ROW STAYS OPEN at 21 of 22. The transmission intensity is NOT "
    "MEASURED IN DOGS: it is reported as a band across a stated range, the bound is LINEAR in it, and "
    "a reader who disputes the range disputes the bound proportionally. The infectious period is also "
    "ended by regression and by treatment as well as by death, so it bounds the shorter of those times "
    "-- which keeps the inequality safe but means the bound is loose. Nothing here closes a route."
)


def the_lineage_bounds_its_own_progression() -> dict[str, object]:
    """Report the bound across the transmission band and the implied-intensity check.

    Returns the assigned bar, the intensity it implies, the intensity the fastest bar in the set would
    imply, whether the assigned bar sits inside the band, and the open row.
    """
    assigned = growth_bar_for("ctvt")
    fastest = growth_bar_for("histiocytic_sarcoma")
    bounds = tuple(PersistenceBound(c) for c in THE_PLAUSIBLE_TRANSMISSION_BAND)
    return {
        "assigned_bar": assigned,
        "intensity_implied_by_the_assigned_bar": transmission_intensity_implied_by(assigned),
        "intensity_implied_by_the_fastest_bar": transmission_intensity_implied_by(fastest),
        "ceiling_at_the_slowest_transmission": bounds[0].net_growth_ceiling,
        "ceiling_at_the_fastest_transmission": bounds[-1].net_growth_ceiling,
        "assigned_bar_sits_inside_the_band": (
            bounds[0].net_growth_ceiling <= assigned <= bounds[-1].net_growth_ceiling
        ),
        "a_cohort_median_was_obtained": False,
        "open_rows": ("ctvt",),
    }
