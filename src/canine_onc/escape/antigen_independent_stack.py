"""The antigen-independent, MOMP-independent stack: what is left for lymphoma L4 and L7.

Report 051 refuted the complement-dependent-cytotoxicity closure of L4 and L7 by computing
that the coupled antigen-negative escape state is populated at every swept corner. That
refutation also sharpened the requirement, because it added a third constraint to the two
report 047 had already established. A route-closing arm for L4 and L7 must be:

1. **MOMP-independent** -- the escaping cell is TP53-null, so anything routing through
   p53 -> BAX/BAK is defeated (report 047);
2. **drug-resistance-independent** -- the escaping cell is in the measured cross-resistant
   tail across CCNU, L-asparaginase/prednisone and rabacfosadine (PMID 38961691);
3. **antigen-independent** -- the escaping cell can drop CD20, which is measured in dogs
   (PMID 41376156, PMID 32002286), so an antigen-directed arm is escapable (report 051).

Exactly two obtainable arms satisfy all three. This module prices that stack and reports what
single unmeasured number stands between it and closure. It does NOT close the routes: the
deciding fraction is unmeasured, and a sweep over a parameter that is unmeasured across its
whole range is a magnitude sweep, not a closure test.

One correction is recorded here. ``momp_independence.MOMP_INDEPENDENT_ARMS`` flags the
oncolytic arm ``obtainable: False`` with the reason "not licensed for dogs". That is the
licensure criterion report 048 identified as the wrong test -- invariant 7's bar is
*evidence*, real data OR a rigorous model -- and report 049 already applied the correction to
half-body radiotherapy, which is obtainable because 75 dogs received it. dCelyvir was given to
dogs in a clinical trial with a measured readout (PMID 36600663), so it is obtainable by the
same standard. The flag was inconsistent with the repository's own criterion, and leaving it
would have understated the stack while overstating nothing.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

__all__ = [
    "ONCOLYTIC_MEASURED_KILL_PER_DAY",
    "STACK_CONSTRAINTS",
    "StackRequirement",
    "cycle_time_upper_bound_days",
    "mitotic_catastrophe_rate_per_day",
    "obtainable_antigen_independent_stack",
    "oncolytic_obtainability_correction",
    "required_mitotic_catastrophe_fraction",
    "stack_requirement",
    "sustained_rate_with_lesion_decay",
    "sweep_stack_closes",
    "why_the_cycle_clock_framing_does_not_close_l4_or_l7",
]

#: Conservative canine-measured oncolytic net rate (PMID 36600663, high-grade glioma).
ONCOLYTIC_MEASURED_KILL_PER_DAY: float = 0.0255

#: The three constraints an L4/L7-closing arm must satisfy at once.
STACK_CONSTRAINTS: tuple[str, ...] = (
    "MOMP-independent (the escaping cell is TP53-null; report 047)",
    "drug-resistance-independent (the cross-resistant tail; PMID 38961691)",
    "antigen-independent (the cell can drop CD20; report 051, PMID 41376156)",
)


def oncolytic_obtainability_correction() -> dict:
    """Why the oncolytic arm's ``obtainable: False`` flag is corrected to True."""
    return {
        "flag_was": False,
        "flag_should_be": True,
        "stated_reason": "not licensed for dogs",
        "why_that_is_the_wrong_test": (
            "Invariant 7 sets the bar at EVIDENCE -- real data OR a rigorous model -- not at "
            "licensure. Report 048 identified this as a criterion error in my own reasoning and "
            "report 049 applied the correction to half-body radiotherapy, which is obtainable "
            "because 75 dogs received it. dCelyvir was likewise given to dogs with a measured "
            "readout (PMID 36600663, 2/7 responders), so the same standard makes it obtainable."
        ),
        "what_it_does_not_change": (
            "The arm's magnitude and its disease transfer are untouched: 0.0255/day, measured in "
            "canine high-grade glioma and transferred to lymphoma. Correcting an obtainability "
            "flag does not improve a rate, and this one is well below the 0.090/day bar on its "
            "own. The correction widens what may be stacked; it closes nothing by itself."
        ),
    }


def required_mitotic_catastrophe_fraction(
    radiation_rate_per_day: float,
    *,
    bar_per_day: float = 0.090,
    oncolytic_kill_per_day: float = ONCOLYTIC_MEASURED_KILL_PER_DAY,
) -> float:
    """Fraction of radiation kill that must take the mitotic-catastrophe route.

    Orthogonal hazards add, so the oncolytic arm's measured rate is credited first and
    radiation must supply the remainder through the MOMP-INDEPENDENT fraction of its kill
    only -- interphase apoptosis runs through p53 -> BAX/BAK and is defeated by the very
    founders this route is about. Returns ``inf`` when radiation delivers nothing, and a
    value above 1.0 when no achievable fraction suffices, which is the honest answer rather
    than a clamp.
    """
    if radiation_rate_per_day <= 0.0:
        return float("inf")
    deficit = bar_per_day - oncolytic_kill_per_day
    if deficit <= 0.0:
        return 0.0
    return deficit / radiation_rate_per_day


@dataclass(frozen=True)
class StackRequirement:
    """What the obtainable antigen-independent stack needs, and whether it is decidable."""

    radiation_rate_per_day: float
    oncolytic_kill_per_day: float
    required_fraction: float
    bar_per_day: float

    def __post_init__(self) -> None:
        if self.bar_per_day <= 0.0:
            raise ValueError("bar must be positive")
        if self.oncolytic_kill_per_day < 0.0:
            raise ValueError("a kill rate may not be negative")

    @property
    def is_achievable(self) -> bool:
        """A fraction above 1.0 is not achievable: radiation cannot be more than all of itself."""
        return self.required_fraction <= 1.0

    @property
    def status(self) -> str:
        """Always sub-closure: the deciding fraction is unmeasured in canine lymphoid cells."""
        return "OPEN" if not self.is_achievable else "OPEN (achievable but unmeasured)"


def stack_requirement(radiation_rate_per_day: float, *, bar_per_day: float = 0.090) -> StackRequirement:
    return StackRequirement(
        radiation_rate_per_day=radiation_rate_per_day,
        oncolytic_kill_per_day=ONCOLYTIC_MEASURED_KILL_PER_DAY,
        required_fraction=required_mitotic_catastrophe_fraction(
            radiation_rate_per_day, bar_per_day=bar_per_day
        ),
        bar_per_day=bar_per_day,
    )


def sweep_stack_closes(
    *,
    mitotic_fraction_range: tuple[float, float] = (0.05, 0.95),
    radiation_rate_per_day: float = 0.8805490245735472,
    n: int = 2000,
    seed: int = 0,
) -> object:
    """Sweep the unmeasured mitotic-catastrophe fraction at the FAVOURABLE radiation rate.

    Deliberately swept at the top of report 045's bracket, which is the most generous reading
    available. If the stack does not close unanimously there, it closes nowhere -- and the
    sweep is reported as a magnitude test rather than a closure test, because the swept
    parameter is unmeasured across its entire range.
    """
    from canine_onc.escape.robustness import sweep

    lo, hi = mitotic_fraction_range
    return sweep(
        "MOMP-independent (mitotic catastrophe) fraction of radiation kill",
        lo,
        hi,
        lambda f: ONCOLYTIC_MEASURED_KILL_PER_DAY + f * radiation_rate_per_day >= 0.090,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the mitotic-catastrophe share of radiation kill in canine lymphoid cells, which "
                "no study reports -- the whole 0.05-0.95 interval is swept, so this is a "
                "MAGNITUDE sweep and not a closure test"
            ),
            (
                "radiation priced at the TOP of report 045's 92x-wide rate bracket, which that "
                "report declared an artifact of the unmeasured inter-fraction delivery window"
            ),
            (
                "the oncolytic arm's 0.0255/day transferred from canine high-grade glioma "
                "(PMID 36600663) to lymphoma"
            ),
        ),
    )


def obtainable_antigen_independent_stack(
    *, radiation_rate_bracket: tuple[float, float] = (0.00960652678705616, 0.8805490245735472)
) -> dict:
    """The consolidated position on lymphoma L4 and L7 after report 051's refutation."""
    lo_r, hi_r = radiation_rate_bracket
    at_best = stack_requirement(hi_r)
    at_worst = stack_requirement(lo_r)
    return {
        "constraints_an_arm_must_satisfy": STACK_CONSTRAINTS,
        "obtainable_arms_that_satisfy_all_three": (
            (
                "oncolytic adenoviral lysis (dCelyvir) -- viral replication ruptures the cell, "
                "requires no apoptotic machinery, uses CAR/integrin entry rather than CD20, and "
                "shares no mechanism with chemotherapy resistance. Measured at 0.0255/day in "
                "canine high-grade glioma (PMID 36600663), transferred to lymphoma"
            ),
            (
                "the mitotic-catastrophe FRACTION of half-body radiotherapy kill -- chromosome "
                "missegregation proceeds to necrotic death without BAX/BAK pore formation, and "
                "radiation is antigen-independent. Obtainable: 75 dogs received HBRT "
                "(PMID 42525883). The fraction itself is unmeasured in canine lymphoid cells"
            ),
        ),
        "arms_excluded_and_why": {
            "caninized anti-CD20 (CDC)": (
                "MOMP-independent but ANTIGEN-dependent -- refuted in report 051, because the "
                "coupled CD20-negative escape state is populated at every swept corner"
            ),
            "radiation interphase apoptosis": (
                "antigen-independent but MOMP-DEPENDENT -- it runs through p53 -> BAX/BAK, the "
                "node TP53-null founders have lost (report 047)"
            ),
            "L-asparaginase": (
                "antigen-independent and arguably MOMP-independent, but the one canine "
                "combination datum for this backbone is NEGATIVE: adding it to rabacfosadine "
                "worsened MPFS, 63 d vs 108 d (PMID 32064697). It contributes 0.0/day"
            ),
            "BH3-mimetic": (
                "acts AT MOMP, so it is not MOMP-independent in the sense these routes need -- "
                "it restores the pathway rather than bypassing it, and the canine B-cell "
                "venetoclax EC50 mean is ~288 uM against ~0.023 uM in T cells (PMID 36433867)"
            ),
        },
        "required_mitotic_fraction_at_best_radiation": at_best.required_fraction,
        "required_mitotic_fraction_at_worst_radiation": at_worst.required_fraction,
        "achievable_at_best": at_best.is_achievable,
        "achievable_at_worst": at_worst.is_achievable,
        "verdict": (
            f"L4 and L7 remain OPEN. The stack reduces both routes to ONE unmeasured number: "
            f"the mitotic-catastrophe share of radiation kill in canine lymphoid cells. At the "
            f"favourable end of report 045's rate bracket that share need only exceed "
            f"{at_best.required_fraction:.3f}, which is plausible; at the unfavourable end it "
            f"would have to exceed {at_worst.required_fraction:.2f}, which is impossible because "
            f"a fraction cannot exceed 1. The bracket is 92x wide and report 045 declared its "
            f"width an artifact of the unmeasured inter-fraction delivery window, so the stack "
            f"is undecidable on present evidence rather than closed or refuted."
        ),
        "why_this_is_not_a_closure": (
            "The deciding parameter is unmeasured across its entire range, so a sweep over it "
            "measures the size of an unmet requirement rather than testing a closure. Grading "
            "PARTIAL on it would be report 032's error for the third time in three reports, and "
            "ClosureLedger would refuse the CLOSED grade outright. Progress here is that two "
            "OPEN routes now share a single named threshold instead of a shrug."
        ),
        "the_two_experiments": (
            (
                "Score mitotic catastrophe (micronuclei, multinucleation) versus interphase "
                "apoptosis (cleaved caspase-3) in irradiated canine lymphoid cells. This is a "
                "slide-scoring readout on cells the field already irradiates, and it is the "
                "single number both routes now turn on."
            ),
            (
                "Report the inter-fraction delivery window for the HBRT protocol of "
                "PMID 42525883. That one interval collapses report 045's 92x rate bracket and "
                "decides which end of the requirement above is the real one."
            ),
        ),
    }


#: Net growth rate at the lymphoma bar, used to derive a hard ceiling on cell-cycle time.
_BAR_PER_DAY_FOR_CYCLE_BOUND: float = 0.090


def cycle_time_upper_bound_days(net_growth_per_day: float = _BAR_PER_DAY_FOR_CYCLE_BOUND) -> float:
    """Hard upper bound on cell-cycle time from the net growth rate: ``ln(2)/g``.

    A tumour cannot net-double faster than its cells divide, so the net doubling time bounds
    the cycle time from ABOVE with no new measurement -- 7.70 days at the 0.090/day bar. Cell
    loss makes the true cycle time shorter, and a shorter cycle means MORE divisions per unit
    time, so this bound is the conservative end for any argument that counts divisions.

    This is the one durable thing the rejected cycle-clock framing below produced.
    """
    if net_growth_per_day <= 0.0:
        raise ValueError("net growth rate must be positive to imply a doubling time")
    return math.log(2.0) / net_growth_per_day


def mitotic_catastrophe_rate_per_day(per_division_hazard: float, cycle_time_days: float) -> float:
    """``-ln(1-h)/Tc`` -- kill rate if every division carried the same catastrophe hazard."""
    if not 0.0 <= per_division_hazard < 1.0:
        raise ValueError("per-division hazard must lie in [0, 1)")
    if cycle_time_days <= 0.0:
        raise ValueError("cycle time must be positive")
    return -math.log(1.0 - per_division_hazard) / cycle_time_days


def sustained_rate_with_lesion_decay(
    initial_hazard: float,
    cycle_time_days: float,
    repair_half_time_days: float,
    window_days: float,
    *,
    max_divisions: int = 200,
) -> float:
    """Sustained kill rate when the catastrophe hazard DECAYS over successive divisions.

    The constant-hazard model above assumes radiation lesions persist through every division
    in the inter-fraction window. They do not: lesions are created per FRACTION and are
    repaired or segregated out within a few cycles, after which the survivors are
    lesion-free until the next fraction. This function sums the logs one fraction delivers
    across all subsequent divisions and divides by the window, which is what a *sustained*
    rate means.
    """
    if window_days <= 0.0:
        raise ValueError("window must be positive")
    if repair_half_time_days <= 0.0:
        raise ValueError("repair half-time must be positive")
    total = 0.0
    for k in range(max_divisions):
        h = min(0.999, initial_hazard * math.exp(-k * cycle_time_days / repair_half_time_days))
        total += -math.log(1.0 - h)
    return total / window_days


def why_the_cycle_clock_framing_does_not_close_l4_or_l7() -> dict:
    """A FOURTH framing tested and rejected, recorded so it is not tried a fifth time.

    The idea was attractive. Report 045 priced radiation as a rate and got a 92x-wide bracket,
    an artifact of the unmeasured inter-fraction delivery window. Mitotic catastrophe seemed to
    escape that, because its natural clock is the CELL CYCLE -- a property of the tumour, not of
    the protocol -- giving a window-free rate ``-ln(1-h)/Tc``. The supporting mechanism is real
    and is worth keeping: TP53 loss removes the G1/S checkpoint, so a p53-null cell cannot
    arrest with unrepaired breaks and carries them into mitosis. The share of radiation kill
    routed through mitotic catastrophe is therefore HIGHER in exactly the cells L4 is about,
    not lower.

    It still fails, for a reason that is arithmetic rather than biological. The constant-hazard
    form is only window-free because it assumes lesions persist through every division. They do
    not. Once the hazard is allowed to decay at a repair half-time, the sustained rate depends
    on the window again -- a 21-day versus 84-day interval moves it fourfold, straddling the
    0.0645/day deficit -- and the model now carries TWO unmeasured parameters (the initial
    hazard and the repair half-time) where report 052 had one. A reframing that multiplies the
    unknowns is not progress.

    What survives: the direction of the TP53 effect, and the hard cycle-time ceiling of
    ``ln(2)/g`` = 7.70 days, which needs no measurement at all.
    """
    tc_max = cycle_time_upper_bound_days()
    deficit = 0.090 - ONCOLYTIC_MEASURED_KILL_PER_DAY
    constant_requirement = 1.0 - math.exp(-deficit * tc_max)
    decay_21 = sustained_rate_with_lesion_decay(0.9, 3.0, 7.0, 21.0)
    decay_84 = sustained_rate_with_lesion_decay(0.9, 3.0, 7.0, 84.0)
    return {
        "the_idea": (
            "price mitotic catastrophe on the CELL-CYCLE clock rather than the protocol clock, "
            "giving a window-free rate -ln(1-h)/Tc and escaping report 045's 92x bracket"
        ),
        "the_supporting_mechanism_is_real": (
            "TP53 loss removes the G1/S checkpoint, so a p53-null cell cannot arrest with "
            "unrepaired double-strand breaks and carries them into mitosis. The MOMP-independent "
            "share of radiation kill is therefore HIGHER in the TP53-null founders this route is "
            "about, not lower. Lymphoid cells are the classic apoptosis-prone exception precisely "
            "BECAUSE p53 is intact; removing it reverts them toward the general case, where "
            "reproductive (mitotic) death dominates clonogenic killing."
        ),
        "why_it_still_fails": (
            "The window-free form holds only if lesions persist through every division in the "
            "window. They do not: lesions arrive per FRACTION and are repaired or segregated out "
            "within a few cycles, leaving survivors lesion-free until the next fraction. Allowing "
            "the hazard to decay restores the window dependence the reframing was meant to escape "
            f"-- {decay_21:.4f}/day over a 21-day interval against {decay_84:.4f}/day over 84 days, "
            f"a {decay_21 / decay_84:.1f}x swing straddling the {deficit:.4f}/day deficit -- and it "
            "adds a SECOND unmeasured parameter (the repair half-time) where report 052 had one. "
            "A reframing that multiplies the unknowns is not progress, and the direction of the "
            "TP53 effect constrains the sign of the fraction without bounding its magnitude, "
            "which is what the bar requires."
        ),
        "constant_hazard_requirement_at_worst_cycle_time": constant_requirement,
        "cycle_time_upper_bound_days": tc_max,
        "what_survives": (
            f"Two things. The direction of the TP53 effect, which is now on the record as a reason "
            f"to expect the mitotic-catastrophe share to be large rather than small. And a hard "
            f"ceiling on cell-cycle time of ln(2)/g = {tc_max:.2f} days, derived from the bar "
            f"itself with no new measurement: a tumour cannot net-double faster than its cells "
            f"divide, and cell loss only shortens the true cycle, which increases the division "
            f"count and so favours closure. At that worst-case cycle time the constant-hazard "
            f"model would need a per-division catastrophe probability above "
            f"{constant_requirement:.3f}."
        ),
        "verdict": (
            "L4 and L7 remain OPEN. This is the fourth framing tested: report 050 claimed a CDC "
            "closure, report 051 refuted it by founder count, report 052 reduced it to one "
            "unmeasured fraction, and this one tried to escape the delivery window and "
            "reintroduced it with an extra unknown attached. Recorded so that a fifth attempt "
            "starts here rather than repeating it."
        ),
    }
