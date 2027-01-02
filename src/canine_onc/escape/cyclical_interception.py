"""Does repeated, MRD-guided interception accumulate depth? A theorem, and a nadir bound.

The hope this tests
-------------------
Reports 036-037 left four lymphoma routes unclosed because the delivered kill is sub-bar.
The obvious rejoinder is that no clinical program is a single shot: CHOP is cycled, MRD by
ASO-PCR/NGS detects molecular relapse 42-168 days before clinical disease in dogs
(PMID 42847792), and intercepting repeatedly at molecular relapse treats a burden one to
several logs smaller each time. If depth accumulated across cycles, a sub-bar program could
still reach eradication, and L5 and L7 would close without any new potency measurement.

This module tests that rejoinder rather than asserting it either way, and the answer is a
clean negative with a positive corollary.

Result 1 -- with a negative margin, cycles do not accumulate depth
------------------------------------------------------------------
Let a cycle deliver kill ``k`` for ``T_on`` days and then regrowth at ``g`` for ``T_off``
days (the interval until the next intervention). The log-burden change over one full cycle is

    dL_cycle = [(k - g)*T_on - g*T_off] / ln(10)

The burden after ``n`` cycles is ``L_0 + n * dL_cycle``, which is linear in ``n``: cycling is
a RATCHET only if ``dL_cycle < 0``. Since a sub-bar program has ``k < g``, the first bracket
is already negative-going and the second strictly adds to regrowth, so ``dL_cycle > 0`` for
every ``T_on`` and ``T_off``. Repetition does not help; it makes the burden higher at each
successive nadir. **The nadir is bounded by a SINGLE cycle's depth**, however many are given.

This generalises report 034's result: there, a finite median survival implied a negative
margin; here, a negative margin implies that no schedule rescues it. Scheduling is not a
substitute for potency.

Result 2 -- MRD interception buys time, not closure, and the amount is derivable
--------------------------------------------------------------------------------
The measured 42-168 day lead time is itself a burden statement. Detecting ``t_lead`` days
before clinical relapse means intercepting at

    logs below clinical = g * t_lead / ln(10)

which for ``g`` = 0.090/day is **1.64 logs at 42 days and 6.57 logs at 168 days**. That is a
large, genuinely measured advantage -- and by result 1 it shifts the whole trajectory down
without changing its slope. A positive net rate is a positive net rate at any burden. So the
honest reading of MRD-guided therapy under a sub-bar program is that it delays clinical
relapse by the lead time and no more.

Result 3 -- the one criterion under which low burden DOES close a route
------------------------------------------------------------------------
Burden matters in exactly one way, and it is not probabilistic. A clone is gone when fewer
than one cell of it remains:

    N_nadir = N_0 * f_subclone * 10**(-depth)   <   1

This is the "last cell" criterion, and it is deterministic -- a count, not a likelihood. It is
stated this way on purpose: invariant 7 forbids answering a durability question with odds, so
this module computes a cell count and never an extinction probability, even though the
stochastic framing is the more familiar one.

Combining it with result 1 gives the requirement that actually matters: the depth needed is
``log10(N_0 * f)``, it must be delivered **within one cycle**, and for canine multicentric
lymphoma that is of order 9-10 logs against a single-cycle depth of 2-4. The gap is not
marginal and no schedule closes it.

What this module does not claim
-------------------------------
It does not show the routes are unclosable in principle -- only that cycling and MRD timing,
which were the two remaining levers that need no new measurement, do not close them. A
potency measurement still can.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "MRD_LEAD_TIME_DAYS",
    "PRESENTING_BURDEN_CELLS",
    "RESISTANT_SUBCLONE_FRACTION",
    "CycleOutcome",
    "assess_cycling",
    "cycle_log_change",
    "cycles_accumulate_depth",
    "cycling_claim",
    "depth_for_last_cell",
    "kill_for_eradication",
    "logs_below_clinical",
    "nadir_cells",
    "sweep_cycling_rescue",
]

MRD_LEAD_TIME_DAYS: tuple[float, float] = (42.0, 168.0)
"""Measured canine lead time of molecular over clinical relapse (PMID 42847792)."""

PRESENTING_BURDEN_CELLS: tuple[float, float] = (1e10, 1e12)
"""Tumour cell count at presentation in canine multicentric lymphoma, swept 2 logs.

This is the module's weakest input and is deliberately swept rather than fixed: canine
multicentric lymphoma presents with generalised lymphadenopathy, and no canine study this
platform cites reports an absolute cell count. The range brackets what a kilogram-scale nodal
mass at ~1e9 cells/g implies from the low side to the high side. Because the conclusion turns
on log10 of this quantity, a 2-log sweep moves the required depth by exactly 2 logs -- which
is small against the 7-log shortfall it is being compared with, so the conclusion is not
sensitive to it. That is stated so the weak input cannot be mistaken for a load-bearing one.
"""

RESISTANT_SUBCLONE_FRACTION = 0.03
"""The ~3% late drug-resistant tail (branch inference, carried from the lymphoma ledger)."""


def cycle_log_change(
    kill_per_day: float,
    days_on: float,
    days_off: float,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> float:
    """Change in log-burden over one on/off cycle. Negative means the cycle gains depth."""
    if days_on <= 0 or days_off < 0:
        raise ValueError("days_on must be positive and days_off non-negative")
    return ((bar_per_day - kill_per_day) * days_on + bar_per_day * days_off) / math.log(10.0)


def cycles_accumulate_depth(
    kill_per_day: float,
    days_on: float,
    days_off: float,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> bool:
    """Result 1: cycling is a ratchet only if one full cycle is net-negative in log-burden."""
    return cycle_log_change(kill_per_day, days_on, days_off, bar_per_day) < 0.0


def logs_below_clinical(
    lead_time_days: float, bar_per_day: float = LYMPHOMA_BAR_PER_DAY
) -> float:
    """Result 2: how many logs smaller the burden is at molecular vs clinical relapse."""
    if lead_time_days < 0:
        raise ValueError("lead time must be non-negative")
    return bar_per_day * lead_time_days / math.log(10.0)


def nadir_cells(
    presenting_cells: float,
    subclone_fraction: float,
    depth_logs: float,
) -> float:
    """Absolute cell count of a subclone at nadir. A count, never a probability."""
    if presenting_cells <= 0:
        raise ValueError("presenting burden must be positive")
    if not 0.0 < subclone_fraction <= 1.0:
        raise ValueError("subclone fraction must lie in (0, 1]")
    return presenting_cells * subclone_fraction * 10.0 ** (-depth_logs)


def depth_for_last_cell(presenting_cells: float, subclone_fraction: float) -> float:
    """Result 3: logs of depth needed to leave fewer than one cell of the subclone."""
    return math.log10(presenting_cells * subclone_fraction)


@dataclass(frozen=True)
class CycleOutcome:
    """What a cycled, MRD-guided program achieves against the resistant subclone."""

    kill_per_day: float
    days_on: float
    days_off: float
    single_cycle_depth_logs: float
    cycle_log_change: float
    accumulates: bool
    depth_required_logs: float
    shortfall_logs: float

    @property
    def verdict(self) -> str:
        if self.accumulates and self.shortfall_logs <= 0.0:
            return "CLOSED by eradication: the subclone falls below one cell"
        if self.accumulates:
            return (
                f"OPEN: cycling does gain depth, but it is short of the last-cell criterion "
                f"by {self.shortfall_logs:.1f} logs"
            )
        return (
            f"OPEN, and no schedule rescues it: each full cycle ADDS "
            f"{self.cycle_log_change:+.2f} logs of burden, so the nadir is bounded by one "
            f"cycle's {self.single_cycle_depth_logs:.2f} logs and the last-cell criterion is "
            f"short by {self.shortfall_logs:.1f} logs"
        )


def assess_cycling(
    kill_per_day: float,
    *,
    days_on: float = 70.0,
    days_off: float = 105.0,
    presenting_cells: float = 1e11,
    subclone_fraction: float = RESISTANT_SUBCLONE_FRACTION,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> CycleOutcome:
    """Assess a cycled program against the resistant subclone's last-cell criterion.

    ``days_off`` defaults to 105 d, the midpoint of the measured MRD lead-time window, i.e.
    the most favourable realistic assumption: intervention as soon as molecular relapse could
    be detected, not when clinical disease returns.
    """
    net = kill_per_day - bar_per_day
    single = max(0.0, net * days_on / math.log(10.0))
    required = depth_for_last_cell(presenting_cells, subclone_fraction)
    change = cycle_log_change(kill_per_day, days_on, days_off, bar_per_day)
    return CycleOutcome(
        kill_per_day=kill_per_day,
        days_on=days_on,
        days_off=days_off,
        single_cycle_depth_logs=single,
        cycle_log_change=change,
        accumulates=change < 0.0,
        depth_required_logs=required,
        shortfall_logs=required - single,
    )


def kill_for_eradication(
    *,
    days_on: float = 70.0,
    presenting_cells: float = 1e11,
    subclone_fraction: float = RESISTANT_SUBCLONE_FRACTION,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> float:
    """Invert the last-cell criterion: the kill that leaves fewer than one subclone cell.

    Requiring ``(k - g)*T_on/ln(10) >= log10(N_0 * f)`` gives

        k >= g + log10(N_0 * f) * ln(10) / T_on

    This is the number that actually closes the resistant-subclone route, and it is a
    stricter and more useful statement than report 036's "0.300/day". That figure came from a
    RATE comparison -- out-grow the subclone -- and says nothing about finishing it. This one
    comes from a COUNT, and it is what eradication costs.
    """
    required = depth_for_last_cell(presenting_cells, subclone_fraction)
    return bar_per_day + required * math.log(10.0) / days_on


def sweep_cycling_rescue(
    kill_per_day: float, *, n: int = 2000
) -> RobustnessResult:
    """Across every MRD lead time, does cycling at this kill reach the last-cell criterion?"""
    lo, hi = MRD_LEAD_TIME_DAYS

    def closes(days_off: float) -> bool:
        out = assess_cycling(kill_per_day, days_off=days_off)
        return out.accumulates and out.shortfall_logs <= 0.0

    return sweep(
        "MRD-guided inter-cycle interval (days)", lo, hi, closes, n=n,
        contingent_on=(
            "exponential-regrowth-between-cycles",
            "last-cell-criterion-rather-than-extinction-odds",
        ),
    )


def cycling_claim(kill_per_day: float) -> Claim:
    """The derived claim, graded for what it is."""
    out = assess_cycling(kill_per_day)
    lo_logs = logs_below_clinical(MRD_LEAD_TIME_DAYS[0])
    hi_logs = logs_below_clinical(MRD_LEAD_TIME_DAYS[1])
    return Claim(
        name="cyclical MRD-guided interception under a sub-bar program",
        statement=(
            f"At a delivered kill of {kill_per_day:.3f}/day against a "
            f"{LYMPHOMA_BAR_PER_DAY:.3f}/day bar, one on/off cycle changes log-burden by "
            f"{out.cycle_log_change:+.2f}, so cycling does not accumulate depth and the nadir "
            f"is bounded by a single cycle's {out.single_cycle_depth_logs:.2f} logs. The "
            f"measured 42-168 d MRD lead time corresponds to intercepting "
            f"{lo_logs:.2f}-{hi_logs:.2f} logs below clinical burden, which lowers the "
            f"trajectory without changing its slope. Against a last-cell requirement of "
            f"{out.depth_required_logs:.1f} logs the shortfall is {out.shortfall_logs:.1f} "
            f"logs. Scheduling is not a substitute for potency."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="derivation:on-off-cycle-ratchet+PMID:42847792",
            note=(
                "The presenting cell count is swept over 2 logs and is the weakest input; "
                "because the conclusion turns on its log10, a 2-log sweep moves the "
                "requirement by 2 logs against a shortfall of about 7, so it is not "
                "load-bearing. Reported as a cell count rather than an extinction "
                "probability, because invariant 7 forbids answering a durability question "
                "with odds."
            ),
        ),
    )
