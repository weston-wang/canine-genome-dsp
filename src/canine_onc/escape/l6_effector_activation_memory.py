"""L6: the accumulating quantity is the effector's activation, not the target's marking.

Report 162. Prices the one term report 161 named as unpriced and pointing toward closure.

Report 161 showed report 160's priming effect is a duty cycle, and that at the measured three-week
lomustine interval it closes the MGMT-deficient stratum and refuses the MGMT-proficient one, which
report 120's rule makes governing. It named one unpriced term that points the other way: whether
priming **accumulates** across cycles. This report prices it, and the answer has two halves, both
already measured in the same paper the mechanism came from.

**Accumulation by recruitment is refused by measurement.** PMID 32198351 reports that the combination
"significantly increased the number of Iba1+ activated mononuclear cells within tumors, **but not the
total number of F4/80+ cells**" -- stated again as "a significant increase in the number of Iba1+
activated macrophages/microglia **despite a minimal change in intratumoural F4/80+ cells**". The
effector *pool* does not grow. Anything that depended on recruiting more phagocytes is refused.

**Accumulation by activation is supported by measurement, in direction but not in time.** The same
observation that refuses recruitment supports activation: the activated fraction *within* the
resident pool rose. So the quantity that can carry memory between cycles is the effector's
**activation state**, not the target's surface marking.

**That changes which decay constant governs, and it is the correction this report turns on.** Report
161 used a 72-hour window taken from the calreticulin translocation peak. Calreticulin is on the
*target*, and a target that is eaten takes its marking with it; a target that is not eaten re-expresses
on its own schedule. The quantity that survives from one cycle to the next is on the *effector*, and
its decay constant is the persistence of the Iba1+ activated state -- which is a different number,
measured in neither species here, and the one this report reduces the route's residue to.

The model
---------
Let ``A`` be the activated fraction of the resident effector pool, normalised so that ``A = 1`` is the
state in which the measured index increase applies. With drug present over a window ``w`` of each
interval ``T``::

    dA/dt = u * (1 - A) * exposure(t)  -  lam * A

Induction saturates at full activation and decay is first order, so ``u`` and ``lam`` are independent
and ``A`` stays in [0, 1]. The periodic steady state is closed-form (``mean_activation``), and the
time-averaged kill uses ``mean A`` exactly where report 161 used the duty cycle.

**Report 161 is the memoryless limit of this model.** As the induction and decay half-times both
shrink against their own windows, ``mean A`` converges on ``w / T``: at 0.001 and 0.05 days it
reproduces report 161's 0.142857 to within 0.35%. ``report_161_is_the_memoryless_limit`` verifies
that, which is what makes this a refinement of report 161 rather than a competing calculation.

What it costs to close the governing stratum
--------------------------------------------
The MGMT-proficient stratum needs ``mean A >= 0.4997``. Solving for the decay half-life:

=======================  ==========================  ====================
induction half-time      required decay half-life    required ratio
=======================  ==========================  ====================
0.25 d                   6.72 d                      26.9x
0.5 d                    7.56 d                      15.1x
1.0 d                    9.83 d                      9.8x
2.0 d                    15.67 d                     7.8x
3.0 d                    22.16 d                     7.4x
=======================  ==========================  ====================

The MGMT-deficient stratum's 0.1071 is met across most of that grid. So **accumulation can close the
governing stratum, but only if the activated state persists about a week or more** -- and the
requirement is a single number about effector biology, with a computed threshold, which nothing in
this platform measures.

Two further measurements from the same paper, both consistent with memory
-------------------------------------------------------------------------
* **Sequential beat concurrent.** "The sequential arm, in which TMZ was given alone in advance
  followed by TMZ plus anti-CD47 antibody, resulted in significantly improved tumour growth inhibition
  and survival as compared to monotherapy **and concurrent treatment arms**." A memoryless effect
  cannot be improved by pre-loading one partner, so this is in-vivo evidence of a persisting primed
  state -- though overlapping toxicity in the concurrent arm is an alternative explanation the
  abstract does not exclude, and this report does not treat the result as decisive.
* **The demonstrating regimen was near-continuous.** Priming was "metronomic TMZ (20 mg per kg) ...
  days 7-9", then combination "days 11, 13, and 15" -- a two-day interval -- with the antibody in the
  other arm given "every 72 h ... for the duration of the study". At a 72-hour window those schedules
  have a duty cycle at or near 1. **The mechanism was established under continuous priming**, so
  report 161's refusal is a statement about the canine lomustine protocol, not about the alkylator
  class.

A pharmacological consequence report 161's limitation did not have
------------------------------------------------------------------
Report 161 doubted a six-day alkylator interval on myelosuppression and cumulative hepatotoxicity.
That objection assumes a priming dose is a cytotoxic dose. It is not: PMID 32198351 found no
significant apoptosis "until the dose exceeded 500 uM" and no HMGB1 release at 50 or 100 uM, while
calreticulin translocated dose-dependently across that range. **Calreticulin translocation is a
sub-apoptotic effect**, which is the metronomic regime by construction -- and the authors called
their own priming phase metronomic. Metronomic alkylator dosing is given to dogs (PMID 27767434
reports metronomic cyclophosphamide in one dog and metronomic chlorambucil in another), but that
report gives no schedule, is not lymphoma, and names neither a nitrosourea nor a CNS compartment, so
nothing here prices a canine metronomic lomustine schedule. The point is narrower: report 161's
toxicity objection does not transfer unchanged to a low-dose frequent schedule.

What this does not do is close the route. ``what_the_activation_memory_model_does_not_show``.

Credit: the duty-cycle operator, the thresholds and the measured interval are report 161's; the
magnitudes, the mechanism and its interruption tests are report 160's; the resident effector bracket
is report 133's; the least-accessible rule is report 120's; report 159's regional minimum still
governs in space and is untouched. All imported, not restated.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_priming_duty_cycle import (
    MEASURED_DOSING_INTERVAL_DAYS,
    duty_cycle,
)
from canine_onc.escape.l6_priming_term import (
    ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
    CALRETICULIN_PEAK_HOURS,
    KINETIC_TRANSFER_FLOOR,
    required_primed_fraction,
)
from canine_onc.escape.robustness import sweep

__all__ = [
    "ACCUMULATION_BY_RECRUITMENT_IS_REFUSED",
    "CALRETICULIN_IS_ON_THE_TARGET_ACTIVATION_IS_ON_THE_EFFECTOR",
    "DECAY_HALF_LIFE_SWEEP_DAYS",
    "INDUCTION_HALF_TIME_SWEEP_DAYS",
    "ActivationRequirement",
    "activation_memory_claim",
    "decide_activation_memory",
    "mean_activation",
    "report_161_is_the_memoryless_limit",
    "required_decay_half_life_days",
    "requirement_grid",
    "sequential_beat_concurrent",
    "sweep_decay_half_life",
    "the_demonstrating_regimen_was_near_continuous",
    "the_priming_dose_is_sub_apoptotic",
    "what_the_activation_memory_model_does_not_show",
]


#: Sweep range for the decay half-life of the activated effector state, in days. The floor is a few
#: hours and the ceiling a season; neither end is measured, which is this report's point.
DECAY_HALF_LIFE_SWEEP_DAYS: tuple[float, float] = (0.1, 90.0)

#: Sweep range for the induction half-time of the activated state, in days.
INDUCTION_HALF_TIME_SWEEP_DAYS: tuple[float, float] = (0.1, 4.0)

ACCUMULATION_BY_RECRUITMENT_IS_REFUSED: str = (
    "PMID 32198351 reports that the combination 'significantly increased the number of Iba1+ "
    "activated mononuclear cells within tumors, but NOT the total number of F4/80+ cells', and "
    "again that there was 'a significant increase in the number of Iba1+ activated "
    "macrophages/microglia despite a minimal change in intratumoural F4/80+ cells'. The effector "
    "pool does not grow. Any accumulation mechanism that depended on recruiting more phagocytes is "
    "refused by measurement, and what remains is a change of state within a fixed pool."
)

CALRETICULIN_IS_ON_THE_TARGET_ACTIVATION_IS_ON_THE_EFFECTOR: str = (
    "Report 161 took its window from the calreticulin translocation peak, 72 hours. But calreticulin "
    "sits on the TARGET: a cell that is eaten takes its marking with it, and a cell that is not "
    "eaten re-expresses on its own schedule, so target marking cannot carry memory from one cycle to "
    "the next. The quantity that can is on the EFFECTOR -- the activated fraction of a resident pool "
    "whose size does not change. Its decay constant is a different number from 72 hours, it is "
    "measured in neither species here, and it is what this route's residue now reduces to."
)


@dataclass(frozen=True)
class ActivationRequirement:
    """What a stratum demands of the activated state's persistence."""

    stratum: str
    index_increase: float
    required_mean_activation: float
    induction_half_time_days: float
    required_decay_half_life_days: float | None

    def __post_init__(self) -> None:
        if not 0.0 < self.required_mean_activation <= 1.0:
            raise ValueError("a required mean activation must lie in (0, 1]")
        if self.induction_half_time_days <= 0.0:
            raise ValueError("an induction half-time must be positive")

    @property
    def is_reachable(self) -> bool:
        """Whether any finite decay half-life meets the requirement at this induction speed."""
        return self.required_decay_half_life_days is not None

    @property
    def required_ratio(self) -> float | None:
        """How many times longer the state must persist than it takes to induce."""
        if self.required_decay_half_life_days is None:
            return None
        return self.required_decay_half_life_days / self.induction_half_time_days


def mean_activation(
    induction_half_time_days: float,
    decay_half_life_days: float,
    primed_window_days: float = CALRETICULIN_PEAK_HOURS / 24.0,
    interval_days: float = MEASURED_DOSING_INTERVAL_DAYS,
) -> float:
    """Periodic steady-state mean of the activated fraction over one dosing interval.

    Solves ``dA/dt = u*(1-A)*exposure - lam*A`` in closed form for a square exposure of
    ``primed_window_days`` in every ``interval_days``, and returns the mean of ``A`` over the cycle.
    Induction saturates at ``A = 1`` so the two rate constants are independent, which is what lets
    this model separate "how fast the state switches on" from "how long it lasts".
    """
    if induction_half_time_days <= 0.0 or decay_half_life_days <= 0.0:
        raise ValueError("both half-times must be positive")
    if primed_window_days <= 0.0 or interval_days <= 0.0:
        raise ValueError("a window and an interval must both be positive")
    u = math.log(2.0) / induction_half_time_days
    lam = math.log(2.0) / decay_half_life_days
    if primed_window_days >= interval_days:
        # Continuous exposure: induction and decay balance at u / (u + lam), never at 1, because
        # the activated state keeps decaying while the drug keeps re-inducing it.
        return u / (u + lam)
    rate = u + lam
    saturation = u / rate
    gap = interval_days - primed_window_days
    decay_in_window = math.exp(-rate * primed_window_days)
    decay_in_gap = math.exp(-lam * gap)
    start = saturation * (1.0 - decay_in_window) * decay_in_gap / (1.0 - decay_in_window * decay_in_gap)
    at_window_end = saturation + (start - saturation) * decay_in_window
    during = saturation * primed_window_days + (start - saturation) * (1.0 - decay_in_window) / rate
    after = at_window_end * (1.0 - decay_in_gap) / lam
    return (during + after) / interval_days


def report_161_is_the_memoryless_limit(
    *, tolerance: float = 0.01
) -> dict[str, object]:
    """Verify this model reproduces report 161's duty cycle when the state carries no memory.

    Report 161's operator is the limit in which the activated state switches on and off quickly
    against its own windows. If this model did not converge there, it would be a competing
    calculation rather than a refinement, and report 161's conclusions would be in doubt rather than
    extended.
    """
    window = CALRETICULIN_PEAK_HOURS / 24.0
    target = duty_cycle(window, MEASURED_DOSING_INTERVAL_DAYS)
    rows = tuple(
        {
            "induction_half_time_days": induction,
            "decay_half_life_days": decay,
            "mean_activation": mean_activation(induction, decay, window),
            "ratio_to_the_duty_cycle": mean_activation(induction, decay, window) / target,
        }
        for induction, decay in ((0.01, 0.5), (0.005, 0.2), (0.001, 0.05))
    )
    tightest = rows[-1]
    assert isinstance(tightest["ratio_to_the_duty_cycle"], float)
    return {
        "report_161_duty_cycle": target,
        "rows": rows,
        "converges": abs(tightest["ratio_to_the_duty_cycle"] - 1.0) <= tolerance,
        "relative_error_at_the_tightest_limit": abs(
            tightest["ratio_to_the_duty_cycle"] - 1.0
        ),
        "why_this_check_matters": (
            "it establishes that this report refines report 161 rather than contradicting it: "
            "report 161's answer is this model's memoryless limit, so every conclusion report 161 "
            "drew holds wherever the activated state does not persist"
        ),
    }


def required_decay_half_life_days(
    index_increase: float,
    induction_half_time_days: float = 1.0,
    *,
    primed_window_days: float = CALRETICULIN_PEAK_HOURS / 24.0,
    interval_days: float = MEASURED_DOSING_INTERVAL_DAYS,
) -> float | None:
    """Smallest decay half-life meeting a stratum's requirement, or None if unreachable.

    Monotone in the decay half-life, so bisection is exact to the stated precision. Returns None
    when even an indefinitely persistent state falls short, which can happen if induction is slow
    relative to the window.
    """
    required = required_primed_fraction(index_increase, KINETIC_TRANSFER_FLOOR)
    ceiling = 1.0e6
    if (
        mean_activation(
            induction_half_time_days, ceiling, primed_window_days, interval_days
        )
        < required
    ):
        return None
    lo, hi = 1.0e-3, ceiling
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if (
            mean_activation(
                induction_half_time_days, mid, primed_window_days, interval_days
            )
            >= required
        ):
            hi = mid
        else:
            lo = mid
    return hi


def requirement_grid(
    induction_half_times: tuple[float, ...] = (0.25, 0.5, 1.0, 2.0, 3.0),
) -> tuple[ActivationRequirement, ...]:
    """What each stratum demands of persistence, across induction speeds."""
    rows: list[ActivationRequirement] = []
    for label, increase in (
        ("MGMT-proficient", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0]),
        ("MGMT-deficient", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[1]),
    ):
        for induction in induction_half_times:
            rows.append(
                ActivationRequirement(
                    stratum=label,
                    index_increase=increase,
                    required_mean_activation=required_primed_fraction(
                        increase, KINETIC_TRANSFER_FLOOR
                    ),
                    induction_half_time_days=induction,
                    required_decay_half_life_days=required_decay_half_life_days(
                        increase, induction
                    ),
                )
            )
    return tuple(rows)


def sequential_beat_concurrent() -> dict[str, object]:
    """In-vivo evidence of a persisting primed state, with its alternative explanation stated."""
    return {
        "what_was_measured": (
            "the sequential arm, TMZ alone in advance then TMZ plus anti-CD47, significantly "
            "improved tumour growth inhibition and survival against monotherapy AND against the "
            "concurrent arm, in both GL261 and CT-2A models (PMID 32198351)"
        ),
        "why_it_indicates_memory": (
            "a memoryless effect cannot be improved by pre-loading one partner: if priming vanished "
            "between doses, concurrent delivery would be at least as good as sequential. That it is "
            "worse means the primed state built during the lead-in was still present when the "
            "partner arrived."
        ),
        "the_alternative_explanation": (
            "overlapping toxicity in the concurrent arm could depress its efficacy without any "
            "persistence of priming. The abstract does not exclude it and this report does not "
            "treat the comparison as decisive -- it is consistent with memory, not proof of it."
        ),
        "treated_as_decisive": False,
    }


def the_demonstrating_regimen_was_near_continuous() -> dict[str, object]:
    """The schedules that established the mechanism, priced as duty cycles."""
    window = CALRETICULIN_PEAK_HOURS / 24.0
    schedules = (
        ("priming phase, metronomic TMZ days 7-9", 1.0),
        ("combination, TMZ and MIAP-410 days 11, 13 and 15", 2.0),
        ("antibody arm, every 72 h for the duration", 3.0),
        ("the canine lomustine protocol report 158 records", MEASURED_DOSING_INTERVAL_DAYS),
    )
    return {
        "rows": tuple(
            {
                "schedule": name,
                "interval_days": interval,
                "duty_cycle_at_a_72_hour_window": duty_cycle(window, interval),
            }
            for name, interval in schedules
        ),
        "the_mechanism_was_established_under_continuous_priming": True,
        "consequence": (
            "report 161's refusal is a statement about the canine lomustine protocol's three-week "
            "interval, not about the alkylator class. Every schedule in the experiment that "
            "demonstrated the effect has a duty cycle at or near 1 against a 72-hour window."
        ),
        "source": "PMID 32198351 methods; the canine interval from report 158's PMID 17338160",
    }


def the_priming_dose_is_sub_apoptotic() -> dict[str, object]:
    """Why report 161's toxicity objection does not transfer unchanged to a frequent schedule."""
    return {
        "apoptosis_threshold_micromolar": 500.0,
        "no_hmgb1_release_at_micromolar": (50.0, 100.0),
        "calreticulin_translocates_across_that_range": True,
        "what_it_means": (
            "calreticulin translocation is a sub-apoptotic effect, so a priming dose need not be a "
            "cytotoxic dose. Report 161 doubted a six-day alkylator interval on myelosuppression "
            "and cumulative hepatotoxicity, an objection that assumes dose-intensification. A "
            "low-dose frequent schedule is a different pharmacological object and that objection "
            "does not transfer to it unchanged."
        ),
        "what_it_does_not_mean": (
            "that such a schedule exists for a canine nitrosourea. PMID 27767434 reports metronomic "
            "cyclophosphamide in one dog and metronomic chlorambucil in another, with no schedule "
            "given, in haemangiosarcoma rather than lymphoma, and names neither a nitrosourea nor a "
            "CNS compartment. Nothing here prices a canine metronomic lomustine regimen, and a "
            "metronomic substitute would have to re-establish the CNS penetration the nitrosourea "
            "arm supplies."
        ),
        "source": "PMID 32198351; PMID 27767434",
    }


def sweep_decay_half_life(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep the activated state's decay half-life at the GOVERNING stratum.

    Informative: the threshold lies inside the swept range. Run at the MGMT-proficient stratum that
    report 120's rule makes decisive, and at a one-day induction half-time.
    """
    lo, hi = DECAY_HALF_LIFE_SWEEP_DAYS
    increase = ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0]
    required = required_primed_fraction(increase, KINETIC_TRANSFER_FLOOR)
    threshold = required_decay_half_life_days(increase, 1.0)
    if threshold is None or not lo < threshold < hi:
        raise ValueError(
            "the required decay half-life left the swept range; report 150's rule makes this sweep "
            "uninformative and it must not be reported as evidence"
        )
    return sweep(
        "decay half-life of the activated effector state, in days",
        lo,
        hi,
        lambda half_life: mean_activation(1.0, half_life) >= required,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "an induction half-time of one day, itself unmeasured; a slower induction raises "
                "the required persistence and a faster one lowers it"
            ),
            (
                "a square drug-exposure window of 72 hours, standing in for a concentration-time "
                "profile in the compartment"
            ),
            (
                "the corner's other inputs at report 157's simultaneous pessimistic ends and the "
                "transfer coefficient at report 160's kinetic floor"
            ),
            (
                "activation normalised so that A = 1 is the state in which the measured index "
                "increase applies, which assumes the in-vitro assay's effectors were fully activated"
            ),
        ),
    )


def what_the_activation_memory_model_does_not_show() -> tuple[str, ...]:
    """The limits."""
    return (
        (
            "That L6 is closed, or that the corner closes in the governing stratum. It shows the "
            "requirement is a persistence of about a week or more and that nothing here measures "
            "that persistence. The route remains PARTIAL and the programme NOT DURABLE."
        ),
        (
            "The decay half-life of the activated state, in any species. It is the quantity this "
            "report reduces the residue to, and it is unmeasured. A canine measurement would decide "
            "the stratum outright, in either direction."
        ),
        (
            "The induction half-time either. Two unmeasured rate constants set the answer, and the "
            "requirement on one depends on the other: at a three-day induction half-time the "
            "required persistence is 22 days rather than 10."
        ),
        (
            "That A = 1 is the right normalisation. It assumes the effectors in the in-vitro assay "
            "that produced the 15% and 70% increases were fully activated. If they were not, the "
            "measured increase understates what full activation delivers and the requirement falls; "
            "if the assay over-activated them relative to the compartment, it rises."
        ),
        (
            "That the exposure window is square, or 72 hours. The window is the period over which "
            "the drug induces activation in the compartment, which is a pharmacokinetic quantity "
            "distinct from the in-vitro calreticulin peak this report borrows it from."
        ),
        (
            "That a canine schedule exists which delivers it. Report 161's toxicity objection does "
            "not transfer to a low-dose frequent schedule, but no canine metronomic nitrosourea "
            "regimen is priced here, and a metronomic substitute would have to re-establish the CNS "
            "penetration the nitrosourea arm supplies."
        ),
        (
            "That the spatial problem has gone away. Report 159's regional minimum still governs in "
            "space: this model's mean activation is a time-average within one region, and the least "
            "permeable region still sets the requirement. Time-averaging does not commute with "
            "taking a minimum over space, and this report does not combine the two."
        ),
    )


def decide_activation_memory() -> dict[str, object]:
    """The decision. The residue is now one measurable effector-biology number."""
    limit = report_161_is_the_memoryless_limit()
    grid = requirement_grid()
    proficient = tuple(r for r in grid if r.stratum == "MGMT-proficient")
    deficient = tuple(r for r in grid if r.stratum == "MGMT-deficient")
    return {
        "term_priced": "whether the priming effect accumulates across cycles",
        "accumulation_by_recruitment": "REFUSED BY MEASUREMENT",
        "accumulation_by_activation": "SUPPORTED IN DIRECTION, UNMEASURED IN TIME",
        "the_persisting_quantity": "the activated fraction of a resident effector pool",
        "report_161_is_the_memoryless_limit": limit["converges"],
        "relative_error_at_the_memoryless_limit": limit[
            "relative_error_at_the_tightest_limit"
        ],
        "required_decay_half_life_days_mgmt_proficient": tuple(
            (r.induction_half_time_days, r.required_decay_half_life_days)
            for r in proficient
        ),
        "mgmt_deficient_requirement_is_met_across_the_grid": all(
            r.is_reachable for r in deficient
        ),
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "what_changed": (
            "the route's residue is now a single measurable quantity about EFFECTOR biology -- the "
            "persistence of an activated state in a resident pool -- with a computed threshold of "
            "roughly a week. Fifty-one reports treated this route's residue as a delivery or "
            "marking problem; recruitment is refused by measurement and marking cannot carry memory, "
            "so what remains is neither."
        ),
        "what_did_not": (
            "no route status moved, no rate was assigned, and report 159's regional minimum still "
            "governs in space independently of anything here"
        ),
    }


def activation_memory_claim() -> Claim:
    """The graded claim."""
    grid = requirement_grid()
    at_one_day = next(
        r
        for r in grid
        if r.stratum == "MGMT-proficient" and r.induction_half_time_days == 1.0
    )
    required = at_one_day.required_decay_half_life_days
    assert required is not None
    return Claim(
        name="L6 residue is the persistence of the activated effector state",
        statement=(
            "Report 161 named accumulation as the one unpriced term pointing toward closure. It "
            "decomposes into two halves, both measured in PMID 32198351. Accumulation by "
            "RECRUITMENT is refused: the combination raised Iba1+ activated mononuclear cells "
            "'but not the total number of F4/80+ cells', so the effector pool does not grow. "
            "Accumulation by ACTIVATION is supported in direction: the activated fraction within "
            "that fixed pool rose. The quantity that carries memory between cycles is therefore on "
            "the EFFECTOR, not on the target -- calreticulin marks a target that takes its marking "
            "with it when eaten -- so the governing decay constant is the persistence of the "
            "activated state and not the 72-hour translocation peak report 161 used. Modelling "
            "activation as saturating induction under drug exposure with first-order decay, whose "
            "memoryless limit reproduces report 161's duty cycle to within "
            f"{float(report_161_is_the_memoryless_limit()['relative_error_at_the_tightest_limit']):.2%}, "
            "the governing MGMT-proficient stratum requires a decay half-life of "
            f"{required:.2f} days at a one-day induction half-time, rising to 22 days if induction "
            "takes three. The MGMT-deficient stratum is met across that grid. The route's residue is "
            "thus one measurable effector-biology number with a computed threshold, and it is "
            "measured in no species here."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 32198351 (Iba1+ activated cells increased while F4/80+ did not; sequential "
                "beat concurrent; priming at days 7-9 then combination days 11, 13, 15; no "
                "apoptosis below 500 uM and no HMGB1 at 50-100 uM); report 161's thresholds and "
                "interval; report 160's magnitudes; PMID 27767434 for metronomic alkylator use in "
                "dogs, without a schedule"
            ),
            note=(
                "A refinement of report 161, not a correction: report 161's answer is this model's "
                "memoryless limit, verified numerically, so its conclusions hold wherever the "
                "activated state does not persist. Two rate constants are unmeasured and the "
                "requirement on one depends on the other, so what is published is the requirement "
                "surface rather than a verdict."
            ),
            transfer_direction=(
                "murine orthotopic glioma and human glioma lines to canine CNS lymphoma; "
                "temozolomide to lomustine within the MGMT-repaired alkylator class; tumour-"
                "associated macrophages and microglia in a mouse brain to a canine CNS compartment"
            ),
            scope="stratum",
            scope_fraction=0.5,
            scope_basis=(
                "the MGMT-proficient stratum, whose fraction of canine lymphoma is unmeasured and "
                "which report 120's rule makes governing at any non-zero size"
            ),
            transferred_value=ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0],
            transferred_from="MGMT-proficient human glioma line U138 phagocytosed by THP-1",
            stipulated_inputs=(
                (
                    "that A = 1, full activation, is the state in which the measured index increase "
                    "applies, i.e. that the in-vitro assay's effectors were fully activated"
                ),
                (
                    "that the drug-exposure window in the compartment is square and 72 hours, "
                    "borrowed from the in-vitro calreticulin peak"
                ),
                (
                    "that activation induces and decays as first-order processes on a fixed pool, "
                    "with no change in the pool's size, as the F4/80 measurement indicates"
                ),
                (
                    "that a time-average within one region may be taken separately from report "
                    "159's minimum over regions, which this report does not combine"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "priming", "effector-memory", "report-162"),
    )
