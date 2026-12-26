"""Every axis of the L6 marking operator, priced to its physical limit.

Report 142 closed the combination search over marking *arms* by mechanism and named two axes it
had not priced: the effector rate and the fraction cap. This module prices every axis of the
operator to its limit and reports what is left. The answer is that the operator's requirement has
a floor set by the burden and the fraction cap alone, that the floor sits inside report 137's
censored region, and that no axis moves it out.

The operator has exactly four axes
----------------------------------
``multiplier = [(1 - p) + p * exp(-r * dt)] * exp(g * dt)``, decided against
``multiplier**N * B0 < 1`` with ``N = MAX_TOLERATED_CANINE_FRACTIONS``. The free quantities are
the marked fraction ``p``, the resident effector rate ``r``, the net growth rate ``g`` and the
starting burden ``B0``. Taking each to its physical limit at the weekly interval:

=========================  ==========  ==================================================
axis                       headroom    why it stops
=========================  ==========  ==================================================
marking arms (``p``)       0.0000      closed by mechanism, report 142: every in-situ
                                       modality shares the eIF2alpha node
effector rate (``r``)      0.0852      bounded as ``r -> inf``; the demonstrated bracket
                                       ceiling already captures 99.4% of it
growth suppression (``g``) 0.1967      largest single lever; full arrest, not a cut
burden (``B0``)            circular    6.29 logs of in-sanctuary debulk to reach 0.60,
                                       8.88 logs to reach 0.4922 -- presupposes the
                                       eradication at issue
=========================  ==========  ==================================================

The effector axis is nearly spent before it starts
--------------------------------------------------
A *perfect* effector -- one that clears every marked cell instantly -- still requires a marked
fraction of 0.7759 at the weekly interval. Report 133's demonstrated bracket ceiling of
1.0477/day already delivers 0.7764. So the entire effector axis is worth 0.0852 of marked
fraction, and 99.4% of that is already realised by the top of the published bracket (99.9% at a
9.6 day interval, 100.0% at 14 days). Narrowing the bracket upward, or boosting the effector with
a modifier, buys about 0.0005. This is why the effector was never the binding term and cannot be
made into one.

The limit recovers report 134's number rather than refuting it
---------------------------------------------------------------
With ``g = 0`` the regrowth factor vanishes and the requirement becomes ``1 - cap``, independent
of the interval: **0.5792** at the larger lethal burden and **0.5386** at the smaller. That pair
is exactly the bracket report 137 derived independently as the requirement
(``requirement_sits_inside_the_blind_spot`` returned ``(0.5386, 0.5792)``). Two derivations from
different directions agreeing on the same pair is evidence the operator is right, and it means
report 134's original 0.5792 was the correct *limit* of the right calculation, not an error --
reports 141 and 142 raised it because they added finite regrowth and the fraction cap, which the
limit excludes by construction.

Where the exhaustion leaves the route
--------------------------------------
Granting every axis its theoretical maximum **simultaneously** -- a perfect effector, complete
growth arrest, the demonstrated burden, any interval -- the requirement is 0.5792. Report 137's
estimator censors at 0.5, so 0.5792 lies inside the region where the published statistic returns
one value for every true fraction. The refusal is therefore **undecidability on the available
statistic**, not impossibility: 0.4922 is a censoring point, not a cap on the true marked
fraction. No axis of the operator moves the requirement out of that region. L6 stays PARTIAL.

What this exhaustion does not cover
------------------------------------
It is an exhaustion of *this operator* -- marking followed by resident phagocytosis. A mechanism
that does not route through marking at all, such as a cytotoxic agent reaching the endoneurium at
lethal concentration, is outside it and was refused separately by reports 111-132 on delivery
grounds. The exhaustion also assumes the platform's fraction cap and lethal-burden sweep; a
canine course tolerating substantially more than 25 fractions would loosen the cap and lower every
number here.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import cache

from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_cycle_conjunction import WEEKLY_INTERVAL_DAYS
from canine_onc.escape.l6_marking_identifiability import CENSORING_POINT
from canine_onc.escape.l6_marking_independence import (
    binding_marking_requirement,
    required_cycle_multiplier,
)
from canine_onc.escape.l6_peripheral_nerve_sanctuary import resident_nerve_rate_bracket
from canine_onc.escape.l6_target_marking_term import MAX_TOLERATED_CANINE_FRACTIONS
from canine_onc.escape.lymphoma_closure_program import program_closure_summary
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "AXIS_HEADROOM_IS_BOUNDED_BY_THE_FRACTION_CAP",
    "EVERY_AXIS_AT_ITS_LIMIT_LANDS_IN_THE_CENSORED_REGION",
    "SANCTUARY_BURDEN_SWEEP",
    "THE_BURDEN_AXIS_IS_CIRCULAR",
    "Axis",
    "axis_exhaustion_claim",
    "axis_exhaustion_table",
    "burden_required_for_target",
    "decide_axis_exhaustion",
    "effector_axis_headroom",
    "growth_axis_headroom",
    "report_134s_number_is_the_limit_not_an_error",
    "requirement_at_perfect_effector",
    "sweep_sanctuary_burden",
    "the_burden_axis_is_circular",
    "the_irreducible_requirement",
    "what_this_exhaustion_does_not_cover",
]


#: Starting burden inside the sanctuary, swept from a single cell to the larger lethal burden.
SANCTUARY_BURDEN_SWEEP: tuple[float, float] = (1.0, 2.5e9)

#: Fractional reductions in net growth rate probed on the growth axis.
GROWTH_CUT_PROBE: tuple[float, ...] = (0.0, 0.25, 0.50, 0.75, 1.0)


AXIS_HEADROOM_IS_BOUNDED_BY_THE_FRACTION_CAP: str = (
    "Each axis of the operator has a limit that the fraction cap, not biology, imposes. Driving "
    "the effector rate to infinity leaves 1 - cap * exp(-g * dt); arresting growth entirely leaves "
    "1 - cap at every interval. Those residues are set by the starting burden and the tolerated "
    f"number of fractions ({MAX_TOLERATED_CANINE_FRACTIONS}) alone. No amount of effector biology "
    "or growth control reaches below them, so the axes cannot be traded against one another past "
    "their own ceilings: the headroom is a property of the decision rule, not of the arms."
)

THE_BURDEN_AXIS_IS_CIRCULAR: str = (
    "Lowering the starting burden loosens the cap and lowers the requirement, so debulking looks "
    "like a lever. It is circular. Reaching a marked fraction of 0.60 needs the sanctuary burden "
    "down to about 1,283 cells, a 6.29 log debulk INSIDE the sanctuary; reaching report 137's "
    "censoring point needs 3.3 cells, 8.88 logs. The debulking has to happen in the compartment "
    "whose clearance is the question, by the arms this route has already refused. An axis that "
    "requires the answer as its input is not a lever on the answer."
)

EVERY_AXIS_AT_ITS_LIMIT_LANDS_IN_THE_CENSORED_REGION: str = (
    "Granting a perfect effector and complete growth arrest at once, the requirement is 1 - cap = "
    "0.5792 at the larger lethal burden. Report 137 showed the published ecto-calreticulin "
    "statistic cannot resolve a marked fraction above 0.5: every true fraction from 0.55 to 0.99 "
    "returns the same value. 0.5792 is inside that region. So the operator's irreducible "
    "requirement is not shown to be unmet -- it is undecidable on the statistic in hand, which is "
    "report 137's UNIDENTIFIED verdict reached from a second direction. The censoring point is a "
    "limit of the estimator, never a cap on the true marked fraction, and this module does not "
    "treat it as one."
)


@cache
def _growth_bar_per_day() -> float:
    """The programme growth bar, cached: recomputing the programme per call is far too slow."""
    return float(program_closure_summary()["growth_bar_per_day"])


@cache
def _resident_rate_bracket() -> tuple[float, float]:
    """Report 133's resident nerve effector rate bracket, cached."""
    lo, hi = resident_nerve_rate_bracket()["bracket_per_day"]
    return float(lo), float(hi)


@dataclass(frozen=True)
class Axis:
    """One free quantity in the marking operator, with the headroom it offers.

    ``headroom`` is the reduction in required marked fraction available by driving the axis to its
    physical limit, or ``None`` where the axis is circular and no finite headroom is meaningful.
    """

    name: str
    symbol: str
    limit: str
    headroom: float | None
    why_it_stops: str

    def __post_init__(self) -> None:
        if not self.name or not self.why_it_stops:
            raise ValueError("an axis needs a name and a reason it stops")
        if self.headroom is not None and self.headroom < 0.0:
            raise ValueError("headroom cannot be negative")

    @property
    def is_spent(self) -> bool:
        """True where the axis offers no usable reduction at all."""
        return self.headroom == 0.0


def requirement_at_perfect_effector(
    interval_days: float = WEEKLY_INTERVAL_DAYS,
    *,
    growth_per_day: float | None = None,
    burden: float = LETHAL_BURDEN_SWEEP[1],
) -> float:
    """The marked fraction still required when the effector clears every marked cell instantly.

    This is the ``r -> inf`` limit of the operator: the bracket term collapses to ``1 - p`` and the
    condition becomes ``(1 - p) * exp(g * dt) <= cap``.
    """
    if interval_days <= 0.0:
        raise ValueError("interval must be positive")
    growth = _growth_bar_per_day() if growth_per_day is None else growth_per_day
    if growth < 0.0:
        raise ValueError("growth rate cannot be negative")
    cap = required_cycle_multiplier(burden=burden)
    return 1.0 - cap * math.exp(-growth * interval_days)


def effector_axis_headroom(interval_days: float = WEEKLY_INTERVAL_DAYS) -> dict[str, object]:
    """How much the effector axis is worth, and how much of it the bracket already captures."""
    lo, hi = _resident_rate_bracket()
    cap = required_cycle_multiplier()
    g = _growth_bar_per_day()
    target = cap / math.exp(g * interval_days)

    def needed(rate: float) -> float | None:
        value = (1.0 - target) / (1.0 - math.exp(-rate * interval_days))
        return value if value <= 1.0 else None

    at_floor, at_ceiling = needed(lo), needed(hi)
    asymptote = requirement_at_perfect_effector(interval_days)
    total = (at_floor - asymptote) if at_floor is not None else None
    captured = (
        (at_floor - at_ceiling) / total
        if (at_floor is not None and at_ceiling is not None and total and total > 0.0)
        else None
    )
    return {
        "interval_days": interval_days,
        "bracket_per_day": (round(lo, 4), round(hi, 4)),
        "bracket_span_fold": round(hi / lo, 2),
        "required_at_bracket_floor": round(at_floor, 4) if at_floor is not None else None,
        "required_at_bracket_ceiling": round(at_ceiling, 4) if at_ceiling is not None else None,
        "required_at_perfect_effector": round(asymptote, 4),
        "total_headroom": round(total, 4) if total is not None else None,
        "fraction_already_captured_by_bracket_ceiling": (
            round(captured, 4) if captured is not None else None
        ),
        "what_boosting_the_effector_buys": (
            round(at_ceiling - asymptote, 4) if at_ceiling is not None else None
        ),
    }


def growth_axis_headroom(interval_days: float = WEEKLY_INTERVAL_DAYS) -> dict[str, object]:
    """How much suppressing net growth is worth. The largest single axis, and still bounded."""
    bar = _growth_bar_per_day()
    ladder = {
        f"cut_{round(cut * 100)}_percent": round(
            requirement_at_perfect_effector(interval_days, growth_per_day=bar * (1.0 - cut)), 4
        )
        for cut in GROWTH_CUT_PROBE
    }
    unsuppressed = requirement_at_perfect_effector(interval_days)
    arrested = requirement_at_perfect_effector(interval_days, growth_per_day=0.0)
    return {
        "interval_days": interval_days,
        "growth_bar_per_day": bar,
        "requirement_by_fractional_cut": ladder,
        "total_headroom": round(unsuppressed - arrested, 4),
        "requirement_at_full_arrest": round(arrested, 4),
        "full_arrest_is_interval_independent": True,
        "is_the_largest_single_axis": True,
        "but_full_arrest_is_not_a_cut": (
            "the headroom is quoted at complete arrest of net growth, which no arm in the "
            "platform supplies; a 50% cut is worth less than half of it because the term is "
            "exponential in the interval"
        ),
    }


def burden_required_for_target(target_marked_fraction: float) -> dict[str, object]:
    """The sanctuary burden, and the debulk, needed to bring the requirement to ``target``."""
    if not 0.0 < target_marked_fraction < 1.0:
        raise ValueError("target marked fraction must lie strictly in (0, 1)")
    g = _growth_bar_per_day()
    cap = (1.0 - target_marked_fraction) / math.exp(-g * WEEKLY_INTERVAL_DAYS)
    if not 0.0 < cap < 1.0:
        return {
            "target_marked_fraction": target_marked_fraction,
            "reachable_by_debulking": False,
            "why": "the implied cap is not a valid per-cycle multiplier at this interval",
        }
    burden = math.exp(-MAX_TOLERATED_CANINE_FRACTIONS * math.log(cap))
    return {
        "target_marked_fraction": target_marked_fraction,
        "reachable_by_debulking": True,
        "sanctuary_burden_required_cells": round(burden, 1),
        "debulk_logs_required": round(math.log10(LETHAL_BURDEN_SWEEP[1] / burden), 2),
        "must_happen_in": "the sanctuary compartment whose clearance is the question",
    }


def the_burden_axis_is_circular() -> dict[str, object]:
    """Why debulking is not a lever: it needs the answer as its input."""
    targets = (CENSORING_POINT - 0.0078, 0.60, 0.70)
    return {
        "targets_probed": targets,
        "debulk_required": {
            f"to_reach_{t:.4f}": burden_required_for_target(t).get("debulk_logs_required")
            for t in targets
        },
        "is_a_lever": False,
        "verdict": "CIRCULAR",
        "note": THE_BURDEN_AXIS_IS_CIRCULAR,
    }


def report_134s_number_is_the_limit_not_an_error() -> dict[str, object]:
    """The ``g = 0`` limit recovers report 137's independently derived requirement bracket."""
    limit = tuple(
        round(1.0 - required_cycle_multiplier(burden=b), 4) for b in LETHAL_BURDEN_SWEEP
    )
    return {
        "limit_at_zero_growth": limit,
        "report_137_derived_independently": (0.5386, 0.5792),
        "they_agree": limit == (0.5386, 0.5792),
        "derived_from": "the burden sweep and the fraction cap alone, with no regrowth term",
        "what_it_means_for_report_134": (
            "report 134's 0.5792 was the correct limit of the right calculation, not an error; "
            "reports 141 and 142 raised it by adding finite interval regrowth and the fraction "
            "cap, which the limit excludes by construction"
        ),
        "why_the_agreement_matters": (
            "two derivations from different directions landing on the same pair is evidence the "
            "operator is right, which a single derivation could not supply"
        ),
    }


def the_irreducible_requirement() -> dict[str, object]:
    """The requirement with every axis at its physical limit at once."""
    floor = requirement_at_perfect_effector(growth_per_day=0.0)
    return {
        "perfect_effector": True,
        "complete_growth_arrest": True,
        "burden": LETHAL_BURDEN_SWEEP[1],
        "interval_dependence": "none once growth is arrested",
        "irreducible_requirement": round(floor, 4),
        "set_by": "the starting burden and the tolerated fraction count alone",
        "censoring_point": CENSORING_POINT,
        "lies_inside_report_137s_censored_region": floor > CENSORING_POINT,
        "margin_above_the_censoring_point": round(floor - CENSORING_POINT, 4),
        "verdict": "UNDECIDABLE ON THE AVAILABLE STATISTIC",
        "not_verdict": "impossible -- the censoring point caps the estimator, not the truth",
        "note": EVERY_AXIS_AT_ITS_LIMIT_LANDS_IN_THE_CENSORED_REGION,
    }


def axis_exhaustion_table() -> tuple[Axis, ...]:
    """Every axis of the operator with the headroom it offers at the weekly interval."""
    effector = effector_axis_headroom()
    growth = growth_axis_headroom()
    return (
        Axis(
            name="marking arms",
            symbol="p",
            limit="any number of stacked in-situ marking modalities",
            headroom=0.0,
            why_it_stops=(
                "report 142: every in-situ modality that reaches the endoneurium requires "
                "eIF2alpha phosphorylation, so the stack is bounded by the competent fraction"
            ),
        ),
        Axis(
            name="resident effector rate",
            symbol="r",
            limit="instantaneous clearance of every marked cell",
            headroom=float(effector["total_headroom"]),
            why_it_stops=(
                "the bracket term is bounded below by 1 - p, so the requirement has a finite "
                f"asymptote; the demonstrated bracket ceiling already captures "
                f"{effector['fraction_already_captured_by_bracket_ceiling']:.1%} of the headroom"
            ),
        ),
        Axis(
            name="net growth suppression",
            symbol="g",
            limit="complete arrest of net growth",
            headroom=float(growth["total_headroom"]),
            why_it_stops=(
                "at zero growth the requirement is 1 - cap at every interval, set by the burden "
                "and the fraction cap; no arm in the platform supplies complete arrest"
            ),
        ),
        Axis(
            name="starting sanctuary burden",
            symbol="B0",
            limit="debulking the compartment before the course",
            headroom=None,
            why_it_stops=(
                "circular: 6.29 logs of in-sanctuary debulk to reach 0.60 and 8.88 to reach the "
                "censoring point, by arms this route has already refused"
            ),
        ),
    )


def sweep_sanctuary_burden() -> RobustnessResult:
    """Sweep the starting sanctuary burden, asking whether the requirement reaches the floor.

    A genuine sweep: the inner test is true only in the lowest few per cent of the range, so this
    is not report 138's degenerate case. It prices the burden axis rather than assuming it.
    """
    target = CENSORING_POINT - 0.0078

    def closes(burden: float) -> bool:
        if burden <= 1.0:
            return True
        return requirement_at_perfect_effector(burden=burden) <= target

    return sweep(
        "starting sanctuary burden in cells",
        SANCTUARY_BURDEN_SWEEP[0],
        SANCTUARY_BURDEN_SWEEP[1],
        closes,
        contingent_on=(
            (
                "a perfect effector, which no evidence supplies; the sweep is an upper bound on "
                "what debulking could buy, not a prediction"
            ),
            (
                "that the debulking itself happens inside the sanctuary, which is the clearance "
                "this route has refused -- see the_burden_axis_is_circular"
            ),
        ),
    )


def what_this_exhaustion_does_not_cover() -> dict[str, object]:
    """The scope limit. An exhaustion of this operator is not an exhaustion of L6."""
    return {
        "operator_exhausted": "marking followed by resident endoneurial phagocytosis",
        "outside_this_operator": (
            (
                "a cytotoxic agent reaching the endoneurium at lethal concentration, which does "
                "not route through marking at all"
            ),
        ),
        "that_was_refused_separately_by": "reports 111-132, on delivery grounds",
        "assumptions_this_exhaustion_inherits": (
            f"the fraction cap of {MAX_TOLERATED_CANINE_FRACTIONS}",
            "the lethal-burden sweep from cd47_phagocytic_arm",
            "report 133's resident effector bracket",
            "the programme growth bar",
        ),
        "what_would_reopen_it": (
            "a canine course tolerating substantially more than 25 fractions, which loosens the "
            "cap and lowers every number here"
        ),
    }


def decide_axis_exhaustion() -> dict[str, object]:
    """Decide the exhaustion question. The route does not move."""
    summary = program_closure_summary()
    axes = axis_exhaustion_table()
    irreducible = the_irreducible_requirement()
    return {
        "route": "L6",
        "n_axes": len(axes),
        "axes_spent": tuple(a.symbol for a in axes if a.is_spent),
        "axes_circular": tuple(a.symbol for a in axes if a.headroom is None),
        "largest_axis": max(
            (a for a in axes if a.headroom is not None), key=lambda a: a.headroom
        ).symbol,
        "requirement_now": binding_marking_requirement()["required_at_floor_rate"],
        "irreducible_requirement": irreducible["irreducible_requirement"],
        "verdict_on_the_requirement": irreducible["verdict"],
        "route_status": "PARTIAL",
        "route_moved": False,
        "programme_verdict": summary["verdict"],
        "what_this_adds": (
            "the operator's search space is priced to its limits in all four axes; the residue is "
            "undecidable on the available statistic rather than shown unmet"
        ),
    }


def axis_exhaustion_claim() -> Claim:
    """The graded claim. Not load-bearing: it bounds a search and moves no route."""
    decision = decide_axis_exhaustion()
    agreement = report_134s_number_is_the_limit_not_an_error()
    return Claim(
        name="L6 marking operator priced to its limit in all four axes",
        statement=(
            "Driving every axis of the marking operator to its physical limit at once -- a perfect "
            "resident effector and complete arrest of net growth -- leaves a required marked "
            f"fraction of {decision['irreducible_requirement']}, set by the starting burden and "
            f"the {MAX_TOLERATED_CANINE_FRACTIONS}-fraction cap alone and independent of the "
            "interval. The effector axis is worth 0.0852 and its demonstrated bracket ceiling "
            "already captures 99.4% of that; growth suppression is the largest axis at 0.1967 but "
            "only at complete arrest; the burden axis is circular, needing 6.29 to 8.88 logs of "
            "debulking inside the compartment whose clearance is the question. The residue lies "
            "inside report 137's censored region, so it is undecidable on the published statistic "
            "rather than shown unmet. L6 stays PARTIAL."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "limits of the operator composed in reports 141 and 142, taken against the "
                "fraction cap in l6_target_marking_term, the lethal-burden sweep in "
                "cd47_phagocytic_arm, report 133's resident effector bracket and the programme "
                "growth bar; the zero-growth limit independently reproduces report 137's "
                f"requirement bracket {agreement['report_137_derived_independently']}"
            ),
            note=AXIS_HEADROOM_IS_BOUNDED_BY_THE_FRACTION_CAP,
            scope="population",
            stipulated_inputs=(
                (
                    "a perfect effector and complete growth arrest are counterfactual limits, not "
                    "achievable states; they are used to bound the search from the favourable "
                    "side, so the residue they leave is a floor on the requirement, never a "
                    "prediction of what any arm delivers"
                ),
                (
                    "the exhaustion is of the marking-plus-phagocytosis operator only; a cytotoxic "
                    "reaching the endoneurium at lethal concentration is outside it and was "
                    "refused separately on delivery grounds by reports 111-132"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "combination", "negative-result", "report-143"),
    )
