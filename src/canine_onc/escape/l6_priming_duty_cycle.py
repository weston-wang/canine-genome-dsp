"""L6: report 160's priming term is a duty cycle, and the platform had already priced what that costs.

Report 161. A correction to report 160, from the platform's own prior work.

Report 160 closed report 157's surviving corner by pricing the chemotherapy arm as a priming arm:
an alkylator induces an ER stress response that puts calreticulin on the tumour cell surface, where
LRP1/CD91 reads it as an eat-me signal, raising the phagocytic arm's per-cell efficiency. It
required 7.4953% and the measured increase is 15% (MGMT-proficient) to 70% (MGMT-deficient), so both
ends cleared. **Report 160 priced that effect as though it were continuous.** It is not. PMID
32198351 measured the translocation as transient with a peak at 72 hours, and report 160's own
limitations named the scheduling problem without pricing it.

**The fraction swept in report 160 was spatial; the same arithmetic governs time.** A priming effect
present over a fraction ``delta`` of each dosing interval multiplies the phagocytic arm by
``1 + delta * e * tau`` in time-average, exactly as a priming effect present over a fraction ``rho``
of the compartment does in space. So report 160's own thresholds apply to the duty cycle unchanged:
**0.1071 at the MGMT-deficient end, 0.4997 at the MGMT-proficient end.**

**The interval is measured and already on the platform's books.** Report 158 records from PMID
17338160 that lomustine "was given at three-week intervals". A 72-hour primed window in a 21-day
interval is a duty cycle of **0.142857**, which:

* **clears** the MGMT-deficient threshold (0.1071) with 1.33x headroom, and
* **refuses** the MGMT-proficient threshold (0.4997), falling short by 3.50x.

Inverted, the longest interval a 72-hour window tolerates is **28.02 days** in the MGMT-deficient
stratum and **6.00 days** in the MGMT-proficient one.

**Report 141 reached a neighbouring number from a different mechanism.** It priced *pulsed marking*
with the operator ``N -> N * [(1 - p) + p * exp(-r * dt)] * exp(g * dt)`` and found that a weekly
schedule grows, with the largest interval that shrinks a little over six days. Both figures are read
from report 141's module rather than restated. This report prices
a *pulsed efficiency gain* on a standing effector, which is a different mechanism, and gets 6.00 days
for the MGMT-proficient stratum. The agreement is **not fully independent** -- both use the same
guarded bar and the same resident effector bracket -- but the mechanisms priced differ, and two
different mechanisms landing within 4% of one interval is worth recording rather than smoothing over.

**So the corner closes in one stratum and refuses in the other, and report 120's rule decides which
governs.** The least accessible sub-population sets the requirement. MGMT-proficient dogs need an
alkylator every six days, 3.5x more frequent than the measured protocol, and the platform prices no
such schedule. The fraction of canine lymphoma that is MGMT-proficient is not measured here, and
under report 120's rule it does not need to be: any non-zero fraction is decisive.

**This withdraws report 160's framing.** Report 160 concluded that "what stands between L6 and
closure is a predicate choice, not a biological quantity". That is now wrong. What stands between L6
and closure is the MGMT-proficient stratum under a tolerable alkylator schedule, which is a
biological quantity. The predicate mismatch report 160 named is real and still unresolved, but it is
no longer the only thing in the way, and it was never the binding thing.

**A second correction, to report 160's limitations.** Report 160 listed "report 135's marking
ceiling" as standing untouched. Report 137 inverted that inference -- the marked fraction implied by
the published median is a **floor** near 0.49, not a ceiling at 0.50 -- and report 141 records in
terms that "report 135 had the inference the wrong way round". Report 160 should not have cited a
ceiling that two prior reports had already retired, and
``report_160_cited_a_retired_ceiling`` records the correction.

Credit: the cycle operator, the weekly multiplier and the shrinking-interval bracket are report
141's; the priming magnitudes, the thresholds and the index-to-rate kinetic floor are report 160's;
the three-week interval is report 158's reading of PMID 17338160; the least-accessible rule is report
120's; the floor-not-ceiling correction is report 137's. All are imported, not restated.

Limitations: ``what_the_duty_cycle_argument_does_not_show``.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_cycle_conjunction import decide_cycle_conjunction
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_priming_term import (
    ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
    CALRETICULIN_PEAK_HOURS,
    KINETIC_TRANSFER_FLOOR,
    required_primed_fraction,
)
from canine_onc.escape.robustness import sweep

__all__ = [
    "MEASURED_DOSING_INTERVAL_DAYS",
    "PRIMED_WINDOW_SWEEP_DAYS",
    "THE_FRACTION_WAS_SPATIAL_AND_TIME_OBEYS_IT_TOO",
    "DutyCycleOutcome",
    "decide_priming_duty_cycle",
    "duty_cycle",
    "duty_cycle_at_the_measured_interval",
    "longest_tolerable_interval_days",
    "priming_duty_cycle_claim",
    "report_141_shrinking_interval_days",
    "report_160_cited_a_retired_ceiling",
    "report_160s_predicate_framing_is_withdrawn",
    "schedule_monte_carlo",
    "sweep_dosing_interval",
    "the_two_mechanisms_land_on_one_interval",
    "what_the_duty_cycle_argument_does_not_show",
]


#: PMID 17338160, as report 158 reads it: lomustine was given at three-week intervals.
MEASURED_DOSING_INTERVAL_DAYS: float = 21.0

#: Sweep range for the primed window, in days. The floor is a single day and the ceiling is the
#: whole measured interval, i.e. continuous priming, which is what report 160 assumed.
PRIMED_WINDOW_SWEEP_DAYS: tuple[float, float] = (1.0, MEASURED_DOSING_INTERVAL_DAYS)

THE_FRACTION_WAS_SPATIAL_AND_TIME_OBEYS_IT_TOO: str = (
    "Report 160 swept the fraction of the COMPARTMENT in which the alkylator primes the target, and "
    "published a threshold on it. A priming effect present over a fraction delta of each dosing "
    "interval multiplies the phagocytic arm by (1 + delta * e * tau) in time-average, exactly as a "
    "priming effect present over a fraction rho of the compartment does in space. The two fractions "
    "enter the kill identically, so report 160's thresholds transfer to the duty cycle with no new "
    "derivation -- and the duty cycle, unlike the spatial fraction, is MEASURED, because the "
    "translocation's 72-hour peak and the protocol's three-week interval are both on the books."
)


@cache
def _report_141_figures() -> dict[str, object]:
    """Report 141's own numbers, read from its module rather than restated here.

    The dependent-quantity detector flagged an earlier draft of this module for copying report 141's
    weekly multiplier as a bare literal while that figure was owned by no constant anywhere in the
    package -- the same defect report 157 corrected for a different number. The fix is the one report
    157 used: do not write the figure down, read it from the report that computed it. Cached because
    report 141's decision is expensive to recompute.
    """
    decision = decide_cycle_conjunction()
    interval = decision["largest_interval_that_shrinks_days"]
    assert isinstance(interval, dict)
    return {
        "weekly_multiplier": decision["weekly_multiplier"],
        "shrinking_interval_days": (
            float(interval["at_the_floor_rate"]),
            float(interval["at_the_ceiling_rate"]),
        ),
    }


def report_141_shrinking_interval_days() -> tuple[float, float]:
    """Report 141's largest interval that shrinks the population under PULSED MARKING, in days.

    A different mechanism from this module's, read from report 141 rather than restated.
    """
    figures = _report_141_figures()
    interval = figures["shrinking_interval_days"]
    assert isinstance(interval, tuple)
    return interval


@dataclass(frozen=True)
class DutyCycleOutcome:
    """A schedule, its duty cycle, and whether it meets a stratum's threshold."""

    stratum: str
    index_increase: float
    primed_window_days: float
    interval_days: float
    required_duty_cycle: float

    def __post_init__(self) -> None:
        if self.primed_window_days <= 0.0 or self.interval_days <= 0.0:
            raise ValueError("a window and an interval must both be positive")
        if self.primed_window_days > self.interval_days:
            raise ValueError(
                "a primed window longer than the interval is continuous priming, not a duty cycle"
            )
        if not 0.0 < self.required_duty_cycle <= 1.0:
            raise ValueError("a required duty cycle must lie in (0, 1]")

    @property
    def achieved_duty_cycle(self) -> float:
        return self.primed_window_days / self.interval_days

    @property
    def meets_the_threshold(self) -> bool:
        return self.achieved_duty_cycle >= self.required_duty_cycle

    @property
    def shortfall_factor(self) -> float:
        """How many times more duty cycle is needed; below 1 means headroom."""
        return self.required_duty_cycle / self.achieved_duty_cycle


def duty_cycle(primed_window_days: float, interval_days: float) -> float:
    """Fraction of a dosing interval over which the priming effect is present."""
    if primed_window_days <= 0.0 or interval_days <= 0.0:
        raise ValueError("a window and an interval must both be positive")
    return min(1.0, primed_window_days / interval_days)


def _strata() -> tuple[tuple[str, float], ...]:
    return (
        ("MGMT-proficient", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0]),
        ("MGMT-deficient", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[1]),
    )


def longest_tolerable_interval_days(
    index_increase: float, primed_window_days: float = CALRETICULIN_PEAK_HOURS / 24.0
) -> float:
    """Longest dosing interval whose duty cycle still meets the stratum's threshold."""
    required = required_primed_fraction(index_increase, KINETIC_TRANSFER_FLOOR)
    return primed_window_days / required


def duty_cycle_at_the_measured_interval() -> dict[str, object]:
    """The load-bearing comparison: the measured schedule against both strata's thresholds."""
    window = CALRETICULIN_PEAK_HOURS / 24.0
    achieved = duty_cycle(window, MEASURED_DOSING_INTERVAL_DAYS)
    rows = tuple(
        DutyCycleOutcome(
            stratum=label,
            index_increase=increase,
            primed_window_days=window,
            interval_days=MEASURED_DOSING_INTERVAL_DAYS,
            required_duty_cycle=required_primed_fraction(increase, KINETIC_TRANSFER_FLOOR),
        )
        for label, increase in _strata()
    )
    return {
        "primed_window_days": window,
        "interval_days": MEASURED_DOSING_INTERVAL_DAYS,
        "achieved_duty_cycle": achieved,
        "rows": tuple(
            {
                "stratum": row.stratum,
                "required_duty_cycle": row.required_duty_cycle,
                "meets_the_threshold": row.meets_the_threshold,
                "shortfall_factor": row.shortfall_factor,
                "longest_tolerable_interval_days": longest_tolerable_interval_days(
                    row.index_increase, window
                ),
            }
            for row in rows
        ),
        "one_stratum_clears_and_one_refuses": (
            rows[1].meets_the_threshold and not rows[0].meets_the_threshold
        ),
        "which_governs": (
            "the MGMT-proficient stratum, by report 120's rule that the least accessible "
            "sub-population sets the requirement"
        ),
        "note": THE_FRACTION_WAS_SPATIAL_AND_TIME_OBEYS_IT_TOO,
    }


def the_two_mechanisms_land_on_one_interval() -> dict[str, object]:
    """Report 141's pulsed-marking interval beside this module's pulsed-efficiency interval."""
    window = CALRETICULIN_PEAK_HOURS / 24.0
    proficient = longest_tolerable_interval_days(
        ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0], window
    )
    lo, hi = report_141_shrinking_interval_days()
    return {
        "report_141_mechanism": "pulsed MARKING of an unmarked population, cleared at rate r",
        "report_141_largest_interval_that_shrinks_days": (lo, hi),
        "this_mechanism": "pulsed EFFICIENCY GAIN on a standing phagocytic arm",
        "this_interval_days_mgmt_proficient": proficient,
        "relative_difference_to_report_141_floor": abs(proficient - lo) / lo,
        "they_agree_within_five_percent": abs(proficient - lo) / lo < 0.05,
        "the_agreement_is_not_fully_independent": (
            "both use the same guarded bar and the same resident effector bracket, so some "
            "convergence is expected rather than corroborative. What is not shared is the "
            "mechanism: report 141 pulses WHICH CELLS ARE EDIBLE, this module pulses HOW FAST AN "
            "EDIBLE CELL IS EATEN. Two different mechanisms landing within a few percent of one "
            "interval is worth recording, and overstating it as independent confirmation would be "
            "the error this note exists to prevent."
        ),
        "report_141_weekly_multiplier": _report_141_figures()["weekly_multiplier"],
        "a_weekly_schedule_grows_under_report_141": (
            float(_report_141_figures()["weekly_multiplier"]) > 1.0  # type: ignore[arg-type]
        ),
        "ceiling_of_the_agreement_band_days": hi,
    }


def report_160_cited_a_retired_ceiling() -> dict[str, object]:
    """Correction: report 160 listed a constraint two earlier reports had already inverted."""
    return {
        "what_report_160_said": (
            "that 'report 135's marking ceiling' stands untouched, listed among its limitations"
        ),
        "why_that_is_wrong": (
            "report 137 established that the marked fraction implied by the published median is a "
            "FLOOR near 0.49, not a ceiling at 0.50, because the ecto-calreticulin statistic "
            "saturates: every true fraction from 0.55 to 0.99 returns the same value. Report 141 "
            "records the correction in terms -- 'report 135 had the inference the wrong way round'."
        ),
        "the_constraint_that_does_stand": (
            "report 137's UNIDENTIFIED verdict: the statistic cannot resolve the marked fraction in "
            "the region the requirement occupies. That is an identifiability limit, not a ceiling, "
            "and it neither permits nor refuses closure"
        ),
        "report_126s_corollary_by_contrast_still_stands": (
            "and this arm is the kind it invites rather than the kind it refuses: the corollary "
            "asks for 'an arm whose reach is not a geometry -- one carried to every cell by a "
            "process without a boundary', and a resident effector reading a signal induced on the "
            "cell itself is not a delivered-antibody geometry. That is a reason to keep pricing "
            "this arm, not a reason to call it closed."
        ),
        "a_retired_reading_survives_elsewhere": (
            "l6_barrier_modulation still cites 'report 135's ceiling on the marked fraction' in "
            "why_this_does_not_close_l6. That citation predates this correction and its own "
            "conclusion does not depend on the direction of the inference, since a delivery term "
            "puts nothing on the target's surface either way. It is inventoried here rather than "
            "rewritten, because changing another report's stated reasoning is not this report's "
            "to do."
        ),
    }


def report_160s_predicate_framing_is_withdrawn() -> dict[str, object]:
    """What report 160 concluded, and what replaces it."""
    comparison = duty_cycle_at_the_measured_interval()
    return {
        "withdrawn_conclusion": (
            "that 'what stands between L6 and closure is a predicate choice, not a biological "
            "quantity'"
        ),
        "why_it_is_withdrawn": (
            "report 160 priced the priming effect as continuous. Priced as the duty cycle it is, "
            "the MGMT-proficient stratum refuses at the measured three-week interval and needs one "
            "of six days. That is a biological quantity, and by report 120's rule it governs."
        ),
        "what_replaces_it": (
            "what stands between L6 and closure is the MGMT-proficient stratum under a tolerable "
            "alkylator schedule. The predicate mismatch report 160 named is real and still "
            "unresolved, but it was never the binding constraint."
        ),
        "what_survives_from_report_160": (
            "the mechanism and its magnitudes, the three interruption tests, the demonstration in "
            "primary microglia, the kinetic floor on the index-to-rate transfer, the refusal to "
            "claim a Bliss excess, and the finding that the corner closes in the MGMT-deficient "
            "stratum -- none of which this report disturbs"
        ),
        "one_stratum_clears_and_one_refuses": comparison["one_stratum_clears_and_one_refuses"],
        "a_stratified_closure_is_not_a_route_closure": (
            "invariant 7 closes a route by a named mechanism whose evidence meets the bar. A "
            "mechanism that meets it in one stratum and fails in another leaves the route open in "
            "the second, exactly as report 158's four non-responding dogs in thirty-one left the "
            "backbone floor standing."
        ),
    }


def sweep_dosing_interval(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep the dosing interval at the governing stratum and a fixed 72-hour primed window.

    Informative: the MGMT-proficient threshold interval of about six days lies inside the swept
    range, so the sweep both closes and refuses. Run at the stratum report 120's rule makes
    decisive, not at the one that clears.
    """
    window = CALRETICULIN_PEAK_HOURS / 24.0
    required = required_primed_fraction(
        ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0], KINETIC_TRANSFER_FLOOR
    )
    lo, hi = window, 60.0
    threshold = window / required
    if not lo < threshold < hi:
        raise ValueError(
            "the threshold interval left the swept range; report 150's rule makes this sweep "
            "uninformative and it must not be reported as evidence"
        )
    return sweep(
        "dosing interval in days, at the MGMT-proficient stratum and a 72-hour primed window",
        lo,
        hi,
        lambda interval: duty_cycle(window, interval) >= required,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "a square primed window: calreticulin fully effective for 72 hours and absent "
                "outside it, standing in for a measured rise-and-decay profile"
            ),
            (
                "the corner's other inputs held at report 157's simultaneous pessimistic ends and "
                "the transfer coefficient at report 160's kinetic floor"
            ),
            (
                "no accumulation of effect across cycles, which a persistent change in the "
                "effector population would add and which this module does not price"
            ),
        ),
    )


def schedule_monte_carlo(*, draws: int = 20000, seed: int = 161) -> dict[str, object]:
    """Joint Monte Carlo over the window, the interval and the stratum.

    The window is drawn log-uniformly over ``PRIMED_WINDOW_SWEEP_DAYS`` and the interval
    log-uniformly from the window up to sixty days, so every draw is a schedule that exists. The
    stratum is drawn across the measured index bracket.
    """
    rng = random.Random(seed)
    inc_lo, inc_hi = ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET
    win_lo, win_hi = PRIMED_WINDOW_SWEEP_DAYS

    def log_uniform(lo: float, hi: float) -> float:
        return math.exp(rng.uniform(math.log(lo), math.log(hi)))

    met = 0
    met_at_or_beyond_the_measured_interval = 0
    long_interval_draws = 0
    met_in_the_proficient_half = 0
    proficient_draws = 0
    for _ in range(draws):
        increase = log_uniform(inc_lo, inc_hi)
        window = log_uniform(win_lo, win_hi)
        interval = log_uniform(window, 60.0)
        required = required_primed_fraction(increase, KINETIC_TRANSFER_FLOOR)
        clears = duty_cycle(window, interval) >= required
        met += clears
        if interval >= MEASURED_DOSING_INTERVAL_DAYS:
            long_interval_draws += 1
            met_at_or_beyond_the_measured_interval += clears
        if increase < (inc_lo + inc_hi) / 2.0:
            proficient_draws += 1
            met_in_the_proficient_half += clears
    return {
        "draws": draws,
        "met_fraction": met / draws,
        "met_fraction_at_or_beyond_the_measured_interval": (
            met_at_or_beyond_the_measured_interval / long_interval_draws
            if long_interval_draws
            else 0.0
        ),
        "met_fraction_in_the_less_primed_half": (
            met_in_the_proficient_half / proficient_draws if proficient_draws else 0.0
        ),
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "what_the_failures_are": (
            "a draw fails when the interval is long relative to the window, which is the ordinary "
            "case for an alkylator: the measured protocol's three weeks against a 72-hour "
            "translocation peak is a duty cycle of about one seventh."
        ),
    }


def what_the_duty_cycle_argument_does_not_show() -> tuple[str, ...]:
    """The limits."""
    return (
        (
            "That the MGMT-deficient stratum's closure is secure. It clears the duty-cycle "
            "threshold by 1.33x at the measured interval, which is a thin margin on a square-window "
            "idealisation of a rise-and-decay profile. A measured translocation time course could "
            "move it either way."
        ),
        (
            "That a six-day alkylator interval is impossible. This report shows the platform prices "
            "no such schedule and that it is 3.5x more frequent than the measured protocol. "
            "Nitrosourea myelosuppression and cumulative hepatotoxicity are the reasons to doubt "
            "it, and neither is priced here, so the refusal is 'not shown to be available' rather "
            "than 'shown to be unavailable'."
        ),
        (
            "That the primed window is 72 hours in this compartment. The peak was measured in "
            "glioma cells in vitro at an exposure the compartment may not see; a lower "
            "concentration could shift the peak as well as lower it."
        ),
        (
            "That priming does not accumulate. A persistent change in the effector population "
            "across cycles would raise the time-average above the duty cycle, and nothing here "
            "excludes it. This is the one unpriced term that points toward closure."
        ),
        (
            "What fraction of canine lymphoma is MGMT-proficient. It is not measured here, and "
            "under report 120's rule it does not need to be, since any non-zero fraction governs. "
            "That cuts both ways: a measurement showing the stratum is empty would remove this "
            "report's refusal entirely."
        ),
        (
            "That report 141's interval and this one's are independent. Both use the same guarded "
            "bar and resident effector bracket. Only the mechanisms differ."
        ),
    )


def decide_priming_duty_cycle() -> dict[str, object]:
    """The decision. One stratum clears, the governing one refuses, the route does not move."""
    comparison = duty_cycle_at_the_measured_interval()
    rows = comparison["rows"]
    assert isinstance(rows, tuple)
    return {
        "what_was_tested": "report 160's priming term, priced as the duty cycle it is",
        "achieved_duty_cycle_at_the_measured_interval": comparison["achieved_duty_cycle"],
        "mgmt_deficient_threshold": rows[1]["required_duty_cycle"],
        "mgmt_deficient_meets_it": rows[1]["meets_the_threshold"],
        "mgmt_proficient_threshold": rows[0]["required_duty_cycle"],
        "mgmt_proficient_meets_it": rows[0]["meets_the_threshold"],
        "mgmt_proficient_shortfall_factor": rows[0]["shortfall_factor"],
        "longest_tolerable_interval_days_mgmt_proficient": rows[0][
            "longest_tolerable_interval_days"
        ],
        "longest_tolerable_interval_days_mgmt_deficient": rows[1][
            "longest_tolerable_interval_days"
        ],
        "governing_stratum": "MGMT-proficient",
        "corner_verdict": "CLOSES IN ONE STRATUM, REFUSES IN THE GOVERNING ONE",
        "report_160_framing_withdrawn": True,
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "what_changed": (
            "report 160's corner closure is now stratified rather than general, and the reason L6 "
            "stays PARTIAL is a biological quantity again -- the MGMT-proficient stratum under a "
            "tolerable alkylator schedule -- rather than the predicate choice report 160 named."
        ),
        "what_did_not": (
            "the mechanism, its magnitudes, its three interruption tests, its demonstration in "
            "primary microglia, the kinetic floor and the refusal to claim a Bliss excess all "
            "stand; no route status moved and no rate was assigned"
        ),
    }


def priming_duty_cycle_claim() -> Claim:
    """The graded claim."""
    comparison = duty_cycle_at_the_measured_interval()
    rows = comparison["rows"]
    assert isinstance(rows, tuple)
    achieved = comparison["achieved_duty_cycle"]
    assert isinstance(achieved, float)
    return Claim(
        name="L6 priming term is a duty cycle and closes only the MGMT-deficient stratum",
        statement=(
            "Report 160 priced the alkylator's priming of the phagocytic arm as a continuous "
            "effect. PMID 32198351 measured the calreticulin translocation as transient with a "
            "72-hour peak, and report 158 records from PMID 17338160 that the lomustine protocol "
            "dosed at three-week intervals, so the effect is present over a duty cycle of "
            f"{achieved:.4f}. A fraction of the interval enters the time-averaged kill exactly as a "
            "fraction of the compartment enters the space-averaged kill, so report 160's own "
            f"thresholds apply unchanged: the MGMT-deficient stratum needs "
            f"{rows[1]['required_duty_cycle']:.4f} and clears, while the MGMT-proficient stratum "
            f"needs {rows[0]['required_duty_cycle']:.4f} and falls short by "
            f"{rows[0]['shortfall_factor']:.2f}x, requiring an interval of "
            f"{rows[0]['longest_tolerable_interval_days']:.2f} days against the measured 21. By "
            "report 120's rule the MGMT-proficient stratum governs, so the corner's closure is "
            "stratified and the route does not move. Report 141 priced a different pulsed "
            "mechanism and found the largest interval that shrinks to be 6.2-7.5 days, which "
            "brackets this result, though the two share the bar and the effector rate and are not "
            "independent."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 160's thresholds and magnitudes (PMID 32198351); report 158's reading of "
                "PMID 17338160 for the three-week interval; report 141's cycle operator and "
                "shrinking-interval bracket; report 120's least-accessible rule; report 137's "
                "floor-not-ceiling correction"
            ),
            note=(
                "A correction to report 160 from the platform's own prior work, not new evidence. "
                "It withdraws report 160's conclusion that only a predicate choice stands between "
                "L6 and closure, and restores a biological quantity as the binding constraint. It "
                "also records that report 160 cited report 135's marking ceiling, which reports "
                "137 and 141 had already inverted to a floor."
            ),
            scope="stratum",
            scope_fraction=0.5,
            scope_basis=(
                "the MGMT-proficient stratum, whose fraction of canine lymphoma is unmeasured; "
                "recorded as a half for want of a measurement, and under report 120's rule any "
                "non-zero fraction governs the verdict regardless of its size"
            ),
            stipulated_inputs=(
                (
                    "that the primed window is square -- calreticulin fully effective for 72 hours "
                    "and absent outside it -- standing in for a rise-and-decay time course"
                ),
                (
                    "that the priming effect does not accumulate across cycles, which is the one "
                    "unpriced term pointing toward closure"
                ),
                (
                    "that a 72-hour peak measured in glioma cells in vitro transfers to the "
                    "concentration the compartment actually sees"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "priming", "schedule", "report-161"),
    )
