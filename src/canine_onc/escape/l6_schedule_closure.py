"""The schedule question, decided against an internally derived reference -- and a correction.

Report 110 reported that substituting dexamethasone makes L6's compartment arm close on rate
(ROBUSTLY_CLOSED, 2002/2002) while failing on schedule. One turn later, this module withdraws half
of that: **the rate closure was conditional on a midpoint.**

What the midpoint was doing
---------------------------
``program_simulation.ARM_TABLE`` carries the nitrosourea at ``cns_access = 0.60``, annotated in
the source as "within report 042's derived phi bracket 0.194-0.994". It is a **midpoint choice
inside a five-fold derived bracket**, not a measurement -- and 0.600 x 0.150 lands on the growth
bar to the digit, which is what made every earlier analysis read as "the steroid carries the whole
decline". Sweeping the bracket the repository itself derived
(``closure_exhaustion.L6_PENETRATION_BRACKET``) instead of taking its midpoint:

=============== ========================= ================= ======================= =========
nitrosourea phi k_cns, worst dexa corner  days to < 1 cell  k_cns, best dexa corner days
=============== ========================= ================= ======================= =========
0.194            0.0529                    never            0.1005                   1725
0.400            0.0838                    never            0.1314                    444
**0.600**        **0.1138**                **767**          **0.1614**               **261**
0.800            0.1438                     344             0.1914                    188
0.994            0.1729                     227             0.2205                    151
=============== ========================= ================= ======================= =========

At the bottom of the bracket the nitrosourea contributes 0.0291/day and the two-arm mechanism is
**sub-bar at the worst steroid corner** -- it does not merely take a long time, it never reaches
one cell. Report 110's ROBUSTLY_CLOSED therefore described the midpoint, not the bracket.
``sweep_nitrosourea_penetration`` re-decides the rate question across the derived bracket and
returns PARAMETER_SENSITIVE. **That correction is owed to report 110 and is made here.**

A reference point that is not imported from somewhere else
----------------------------------------------------------
Report 110 compared the required schedule against a measured canine *topical* dexamethasone study
and then, correctly, refused to treat that study's 112 days as a ceiling. That left the schedule
question decided by nothing in particular. This module replaces it with a quantity derived inside
the model:

    the systemic programme must run until the reservoir is empty, which at
    ``k_sys = 0.250/day`` against a growth bar of 0.090/day takes
    ``ln(1e11) / 0.160 = 158.3 days``.

A compartment arm that finishes inside that window imposes **no additional treatment duration at
all** -- the schedule is exactly the systemic programme's own. One that does not finish inside it
extends the course by the difference, and that extension is what has to be justified against
toxicity. The criterion needs no toxicity ceiling and no transferred number; it is a comparison
between two outputs of the same model.

Against it, the answer is unambiguous and negative. The nitrosourea access required for the
compartment to impose no added duration is:

- **0.9445** at the best dexamethasone corner -- inside the derived bracket, but in its top 6%;
- **above 1.0, i.e. physically impossible**, at the worst dexamethasone corner and at *both*
  prednisolone corners.

Over the joint space -- nitrosourea penetration across its derived bracket, crossed with the
dexamethasone efflux bracket, crossed with the measured P-gp induction range, crossed with the
declared seeding sweep -- 20,000 draws give:

- reaches one cell at all: **77.92%**
- finishes inside the reservoir window: **1.62%**

The conclusion
--------------
**L6 cannot be closed on the evidence and the models this programme has.** Not because a
measurement is missing -- report 109 priced the parameter that was called unpriceable, and report
110 moved it with a second measurement -- but because when every quantity in the chain is swept
across the range its own evidence supports, 98% of that space requires a course longer than the
systemic programme it is attached to, and a fifth of it never clears the compartment at all.

Closing the route from here would require fixing the nitrosourea's penetration at the top 6% of a
five-fold derived bracket *and* the steroid's efflux at the favourable edge of its assay *and*
assuming no P-gp induction over a four-month course. Each of those is a choice the data permits;
taking all three together because they jointly produce a closure is fitting the parameters to the
verdict. It is refused, for the fifth time in this line of work, and the refusal is the result.

What would actually close it
----------------------------
One measurement, and it is the same one in every direction: **a canine CSF-to-plasma ratio for
lomustine.** Nothing in this analysis found one, and the whole five-fold bracket exists because of
its absence. At the bracket's top the route closes at the best steroid corner; at its midpoint the
course runs 261-767 days; at its bottom the mechanism is sub-bar. No other single number in the
chain has that much leverage -- the steroid's efflux ratio moves the verdict by a factor the
nitrosourea bracket moves it by five.

Limitations
-----------
The reservoir-window criterion is a modelling convention, not a clinical one: a course that runs
slightly longer than the systemic programme is not thereby undeliverable, and the criterion draws
a sharp line through a continuous quantity. It is adopted because it is internal and stated, not
because it is the only defensible line; ``days_beyond_the_reservoir_window`` reports the
continuous quantity so the line can be moved by anyone who disagrees with where it sits. The
penetration bracket is report 042's derivation, carried unchanged. Nothing here is a clinical
recommendation.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.closure_exhaustion import L6_PENETRATION_BRACKET
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_glucocorticoid_access import (
    LYMPHOMA_BAR_PER_DAY,
    MEASURED_INDUCTION_FACTOR,
    NITROSOUREA_RATE_PER_DAY,
    NON_PGP_EFFLUX_FLOOR,
    PREDNISOLONE_EFFLUX_RATIO,
    PREDNISOLONE_RATE_PER_DAY,
)
from canine_onc.escape.l6_intrathecal_arm import (
    SEEDING_RATE_SWEEP_PER_DAY,
    SYSTEMIC_BURDEN_CELLS,
)
from canine_onc.escape.l6_steroid_substitution import (
    DEXAMETHASONE_EFFLUX_RATIO,
    days_to_clear_the_compartment,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

#: ARM_TABLE's value for the nitrosourea, and what it actually is.
ARM_TABLE_NITROSOUREA_ACCESS = 0.60

THE_MIDPOINT_WAS_DOING_THE_WORK = (
    f"ARM_TABLE carries the nitrosourea at cns_access = {ARM_TABLE_NITROSOUREA_ACCESS}, annotated "
    f"in its own source as 'within report 042's derived phi bracket 0.194-0.994'. It is a "
    f"midpoint choice inside a five-fold derived bracket, and "
    f"{ARM_TABLE_NITROSOUREA_ACCESS} * {NITROSOUREA_RATE_PER_DAY} lands on the growth bar to the "
    f"digit, which is what made every earlier analysis read as 'the steroid carries the whole "
    f"decline'. Report 110's ROBUSTLY_CLOSED described that midpoint, not the bracket."
)

REPORT_110S_RATE_CLOSURE_IS_WITHDRAWN = (
    "Report 110 reported the rate question as ROBUSTLY_CLOSED (2002/2002) on the substituted "
    "steroid. That sweep held the nitrosourea at ARM_TABLE's midpoint. Swept across report 042's "
    "derived penetration bracket the same question returns PARAMETER_SENSITIVE, and at the "
    "bracket's lower end the two-arm mechanism is SUB-BAR at the worst steroid corner -- it does "
    "not take a long time, it never reaches one cell. The schedule finding of report 110 stands; "
    "its rate finding is withdrawn as conditional on an unstated parameter choice."
)


def reservoir_clearance_days(
    *,
    systemic_kill_per_day: float = NITROSOUREA_RATE_PER_DAY + PREDNISOLONE_RATE_PER_DAY,
    systemic_cells: float = SYSTEMIC_BURDEN_CELLS,
) -> float:
    """Days for the systemic reservoir to reach one cell: the duration the programme runs anyway.

    This is the reference the schedule question is decided against. It is an output of the same
    model as the schedule itself, so no toxicity ceiling and no transferred number enters.
    """
    net = systemic_kill_per_day - LYMPHOMA_BAR_PER_DAY
    if net <= 0.0:
        raise ValueError("a systemic arm at or below the bar never empties the reservoir")
    return math.log(systemic_cells) / net


def compartment_rate(nitrosourea_access: float, steroid_access: float) -> float:
    """``k_cns`` for the two-arm mechanism at a given nitrosourea and steroid access."""
    for name, value in (("nitrosourea", nitrosourea_access), ("steroid", steroid_access)):
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"{name} access must lie in [0, 1]")
    return (
        nitrosourea_access * NITROSOUREA_RATE_PER_DAY + steroid_access * PREDNISOLONE_RATE_PER_DAY
    )


def _steroid_corners(efflux_ratio: float) -> tuple[float, float]:
    """(worst, best): the induced lower edge and the P-gp-attributable upper edge."""
    return (
        (1.0 / efflux_ratio) / MEASURED_INDUCTION_FACTOR[1],
        NON_PGP_EFFLUX_FLOOR / efflux_ratio,
    )


@dataclass(frozen=True)
class ScheduleVerdict:
    """Whether a mechanism's compartment arm adds treatment duration to the systemic programme."""

    nitrosourea_access: float
    steroid_access: float
    compartment_rate_per_day: float
    days_to_one_cell: float | None
    reservoir_days: float

    @property
    def reaches_one_cell(self) -> bool:
        return self.days_to_one_cell is not None

    @property
    def adds_no_duration(self) -> bool:
        return self.days_to_one_cell is not None and self.days_to_one_cell <= self.reservoir_days

    @property
    def days_beyond_the_reservoir_window(self) -> float | None:
        """The continuous quantity behind the boolean, so the line can be moved."""
        if self.days_to_one_cell is None:
            return None
        return max(0.0, self.days_to_one_cell - self.reservoir_days)

    @property
    def is_sub_bar(self) -> bool:
        return self.compartment_rate_per_day <= LYMPHOMA_BAR_PER_DAY


def schedule_verdict(
    nitrosourea_access: float,
    steroid_access: float,
    *,
    seeding_rate_per_day: float = SEEDING_RATE_SWEEP_PER_DAY[1],
) -> ScheduleVerdict:
    """Decide one point of the joint space."""
    k_cns = compartment_rate(nitrosourea_access, steroid_access)
    k_sys = NITROSOUREA_RATE_PER_DAY + PREDNISOLONE_RATE_PER_DAY
    days = (
        None
        if k_cns <= LYMPHOMA_BAR_PER_DAY
        else days_to_clear_the_compartment(
            compartment_kill_per_day=k_cns,
            systemic_kill_per_day=k_sys,
            seeding_rate_per_day=seeding_rate_per_day,
            horizon_days=3000.0,
            step_days=1.0,
        )
    )
    return ScheduleVerdict(
        nitrosourea_access=nitrosourea_access,
        steroid_access=steroid_access,
        compartment_rate_per_day=k_cns,
        days_to_one_cell=days,
        reservoir_days=reservoir_clearance_days(),
    )


def penetration_table() -> tuple[tuple[float, ScheduleVerdict, ScheduleVerdict], ...]:
    """``(nitrosourea phi, worst dexa corner, best dexa corner)`` across the derived bracket."""
    worst, best = _steroid_corners(DEXAMETHASONE_EFFLUX_RATIO)
    lo, hi = L6_PENETRATION_BRACKET
    points = (lo, 0.400, ARM_TABLE_NITROSOUREA_ACCESS, 0.800, hi)
    return tuple(
        (phi, schedule_verdict(phi, worst), schedule_verdict(phi, best)) for phi in points
    )


def sweep_nitrosourea_penetration(
    *, steroid_efflux_ratio: float = DEXAMETHASONE_EFFLUX_RATIO
) -> RobustnessResult:
    """Report 110's rate question, re-decided across the derived bracket. PARAMETER_SENSITIVE.

    Report 110 held the nitrosourea at ARM_TABLE's midpoint and reported ROBUSTLY_CLOSED. This is
    the same question with the midpoint replaced by the bracket the repository derived.
    """
    worst, _best = _steroid_corners(steroid_efflux_ratio)
    lo, hi = L6_PENETRATION_BRACKET
    return sweep(
        "nitrosourea CNS penetration, across report 042's derived bracket",
        lo,
        hi,
        lambda phi: schedule_verdict(phi, worst).reaches_one_cell,
        contingent_on=(
            (
                "the worst corner of the steroid's access bracket: the induced lower edge of a "
                "measured efflux ratio"
            ),
            "report 042's derived penetration bracket, carried unchanged",
            (
                "report 094's pinned lethal-burden depth and the one-time CNS partition of 1e-4 "
                "as the compartment's starting burden"
            ),
        ),
    )


def sweep_schedule_adds_no_duration(
    *, steroid_efflux_ratio: float = DEXAMETHASONE_EFFLUX_RATIO
) -> RobustnessResult:
    """The schedule question against the reservoir window, across the derived bracket."""
    _worst, best = _steroid_corners(steroid_efflux_ratio)
    lo, hi = L6_PENETRATION_BRACKET
    return sweep(
        "nitrosourea CNS penetration, deciding whether the compartment adds treatment duration",
        lo,
        hi,
        lambda phi: schedule_verdict(phi, best).adds_no_duration,
        contingent_on=(
            (
                "the BEST corner of the steroid's access bracket, which is the generous reading; "
                "at the worst corner no penetration in [0, 1] satisfies the criterion"
            ),
            (
                "the reservoir-window criterion, a stated modelling convention rather than a "
                "clinical one; days_beyond_the_reservoir_window reports the continuous quantity"
            ),
        ),
    )


def threshold_penetration_for_no_added_duration(
    steroid_access: float, *, seeding_rate_per_day: float = SEEDING_RATE_SWEEP_PER_DAY[1]
) -> float | None:
    """Nitrosourea access at which the compartment finishes inside the reservoir window.

    Returns None when no access in [0, 1] satisfies it -- i.e. when the requirement is physically
    impossible rather than merely unmet.
    """
    if not schedule_verdict(
        1.0, steroid_access, seeding_rate_per_day=seeding_rate_per_day
    ).adds_no_duration:
        return None
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2.0
        if schedule_verdict(
            mid, steroid_access, seeding_rate_per_day=seeding_rate_per_day
        ).adds_no_duration:
            hi = mid
        else:
            lo = mid
    return hi


def the_requirement_at_every_corner() -> dict[str, float | None]:
    """Required nitrosourea access at each steroid corner. None means impossible."""
    dexa_worst, dexa_best = _steroid_corners(DEXAMETHASONE_EFFLUX_RATIO)
    pred_worst, pred_best = _steroid_corners(PREDNISOLONE_EFFLUX_RATIO)
    return {
        "dexamethasone, best corner": threshold_penetration_for_no_added_duration(dexa_best),
        "dexamethasone, worst corner": threshold_penetration_for_no_added_duration(dexa_worst),
        "prednisolone, best corner": threshold_penetration_for_no_added_duration(pred_best),
        "prednisolone, worst corner": threshold_penetration_for_no_added_duration(pred_worst),
    }


def the_joint_space(*, n: int = 20000, seed: int = 0) -> dict[str, object]:
    """Monte Carlo over every swept quantity in the chain at once.

    Nitrosourea penetration across its derived bracket, the steroid's efflux ratio across the
    P-gp-attributable-to-raw range, P-gp induction across its measured range, and the seeding rate
    across its declared decades. Reported as counts, never as a probability of durability: the
    route verdict is the conjunction, and this is a diagnostic of where the conjunction fails.
    """
    rng = random.Random(seed)
    lo_phi, hi_phi = L6_PENETRATION_BRACKET
    lo_er = DEXAMETHASONE_EFFLUX_RATIO / NON_PGP_EFFLUX_FLOOR
    lo_sig, hi_sig = SEEDING_RATE_SWEEP_PER_DAY
    reaches = 0
    inside = 0
    sub_bar = 0
    for _ in range(n):
        phi = rng.uniform(lo_phi, hi_phi)
        steroid = 1.0 / rng.uniform(lo_er, DEXAMETHASONE_EFFLUX_RATIO)
        steroid /= rng.uniform(1.0, MEASURED_INDUCTION_FACTOR[1])
        sigma = 10.0 ** rng.uniform(math.log10(lo_sig), math.log10(hi_sig))
        v = schedule_verdict(phi, steroid, seeding_rate_per_day=sigma)
        if v.is_sub_bar:
            sub_bar += 1
        if v.reaches_one_cell:
            reaches += 1
            if v.adds_no_duration:
                inside += 1
    return {
        "n_draws": n,
        "reaches_one_cell": reaches,
        "reaches_one_cell_percent": reaches / n * 100.0,
        "finishes_inside_the_reservoir_window": inside,
        "finishes_inside_percent": inside / n * 100.0,
        "sub_bar_draws": sub_bar,
        "sub_bar_percent": sub_bar / n * 100.0,
        "not_a_probability_of_durability": (
            "these are counts over a parameter box, not odds. The route verdict is a conjunction "
            "and is reported as a boolean; this function exists to say WHERE the conjunction "
            "fails, which is in the schedule and not in the rate."
        ),
    }


def l6_is_not_closable_on_this_evidence() -> dict[str, object]:
    """The negative result, stated as a result."""
    joint = the_joint_space()
    return {
        "verdict": "L6 remains PARTIAL and is not closable on the evidence this programme holds",
        "why_not_a_missing_measurement": (
            "report 109 priced the parameter report 068 called unpriceable, and report 110 moved "
            "it with a second measurement. The route is not blocked on an absent number. It is "
            "blocked because when every quantity in the chain is swept across the range its own "
            f"evidence supports, {joint['finishes_inside_percent']:.2f}% of that space finishes "
            "inside the duration the systemic programme runs anyway, and "
            f"{100.0 - joint['reaches_one_cell_percent']:.2f}% never clears the compartment at all."
        ),
        "what_closing_it_from_here_would_require": (
            "fixing the nitrosourea's penetration in the top 6% of a five-fold derived bracket, "
            "AND the steroid's efflux at the favourable edge of its assay, AND no P-gp induction "
            "over a four-month course. Each is a choice the data permits. Taking all three "
            "together because they jointly produce a closure is fitting the parameters to the "
            "verdict."
        ),
        "refused": True,
        "the_one_measurement_with_leverage": (
            "a canine CSF-to-plasma ratio for lomustine. The five-fold bracket exists because of "
            "its absence: at the top the route closes at the best steroid corner, at the midpoint "
            "the course runs 261-767 days, at the bottom the mechanism is sub-bar. No other "
            "single number in the chain moves the verdict as far."
        ),
        "report_110_correction": REPORT_110S_RATE_CLOSURE_IS_WITHDRAWN,
        "joint_space": joint,
    }


def schedule_closure_claim() -> Claim:
    """What is claimed: a negative result, and a correction to the report before it."""
    joint = the_joint_space()
    corners = the_requirement_at_every_corner()
    best = corners["dexamethasone, best corner"]
    return Claim(
        name="L6 is not closable on this programme's evidence, and report 110's rate closure is withdrawn",
        statement=(
            f"ARM_TABLE's nitrosourea CNS access of {ARM_TABLE_NITROSOUREA_ACCESS} is the midpoint "
            f"of report 042's derived bracket {L6_PENETRATION_BRACKET}, and it lands on the growth "
            f"bar to the digit. Report 110's ROBUSTLY_CLOSED rate verdict held that midpoint; "
            f"swept across the bracket the same question returns "
            f"{sweep_nitrosourea_penetration().verdict.name}, and at the bracket's lower end the "
            f"mechanism is sub-bar rather than slow. Deciding the schedule against an internal "
            f"reference -- the {reservoir_clearance_days():.1f} days the systemic programme runs "
            f"anyway -- the nitrosourea access required for the compartment to add no duration is "
            f"{best:.4f} at the best steroid corner and physically impossible at the worst corner "
            f"and at both prednisolone corners. Over the joint space of every swept quantity, "
            f"{joint['reaches_one_cell_percent']:.2f}% of draws clear the compartment at all and "
            f"{joint['finishes_inside_percent']:.2f}% finish inside that window. L6 is not "
            f"closable on this evidence, and closing it would require taking three permitted "
            f"parameter choices together because they jointly produce a closure."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 042's derived penetration bracket via "
                "closure_exhaustion.L6_PENETRATION_BRACKET, PMID 22464980's measured efflux "
                "ratios, and report 107's two-compartment exchange model"
            ),
            note=(
                "This is a negative result and a correction, not a closure. The correction is "
                "owed to report 110, published one commit earlier, whose rate finding was "
                "conditional on a parameter choice it did not state. The reservoir-window "
                "criterion is a stated modelling convention and not a clinical threshold; it "
                "draws a sharp line through a continuous quantity, and "
                "days_beyond_the_reservoir_window reports that quantity so the line can be moved "
                "by anyone who disagrees with where it sits. Moving it does not change the "
                "corners where the requirement exceeds 1.0, which are impossible at any line."
            ),
            transfer_direction="none for the penetration bracket -- canine derivation; the steroid efflux transfer is report 109's, unchanged",
            stipulated_inputs=(
                (
                    "the reservoir-window criterion: that a compartment arm finishing inside the "
                    "systemic programme's own duration adds no schedule"
                ),
                "report 042's penetration bracket, carried unchanged and not re-derived",
                (
                    "ARM_TABLE's model that an arm's CNS access multiplies its systemic rate, "
                    "which is not measured per arm"
                ),
                (
                    "report 094's pinned lethal-burden depth and report 107's one-time CNS "
                    "partition of 1e-4 as the compartment's starting burden"
                ),
            ),
        ),
    )


__all__ = [
    "ARM_TABLE_NITROSOUREA_ACCESS",
    "REPORT_110S_RATE_CLOSURE_IS_WITHDRAWN",
    "THE_MIDPOINT_WAS_DOING_THE_WORK",
    "ScheduleVerdict",
    "compartment_rate",
    "l6_is_not_closable_on_this_evidence",
    "penetration_table",
    "reservoir_clearance_days",
    "schedule_closure_claim",
    "schedule_verdict",
    "sweep_nitrosourea_penetration",
    "sweep_schedule_adds_no_duration",
    "the_joint_space",
    "the_requirement_at_every_corner",
    "threshold_penetration_for_no_added_duration",
]
