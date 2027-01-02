"""L6 nerve arm, term 7: the brake can be carried in, because the cell loads before it crosses.

Report 151. Continues reports 146-150.

Report 150 reduced the peripheral-nerve arm to a single open term: **release of the SIRPalpha brake
inside the compartment**. That term has been refused on ``cd47_arm.cns_access = 0.002`` -- "an
Fc-fusion protein, priced at the caninised anti-CD20 mAb's measured barrier penetration".

That refusal is the one this platform has already ruled inadmissible. :mod:`l6_effector_reach`
carries ``THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM``, which states that a blockade agent's
effect tracks fractional receptor occupancy ``C/(C+K_D)``, which saturates, so a linear reach
coefficient "understates it by however far the compartment concentration sits up the binding curve",
and ends: *"this module does not patch the type -- it records that the refusal must not come from
there."* The refusal has come from there for eighteen reports. That module even defines
:func:`l6_effector_reach.occupancy` and then declines to use it, because no ``K_D`` was in hand.

This report does two things the platform has not done.

**1. It applies the saturable conversion the platform said must be applied.** Occupancy at the
compartment is ``theta_local = occupancy(a * C_plasma, K_D)`` with ``a = 0.002``, not ``0.002``. The
quantity that decides it is the dimensionless ratio ``R = C_plasma / K_D``, which collapses the two
unknowns (dose and affinity) into one and is the same device report 149 used to turn its question
into a sign test. ``theta_local = aR/(1+aR)``: at ``R = 500`` the compartment is at **half**
occupancy, not 0.2%.

**2. It builds the mechanism the barrier does not bound.** Report 126's corollary
``L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM`` says L6 "can only be closed by an arm whose reach is not a
geometry -- one carried to every cell by a process without a boundary." The platform then paid for
exactly such a process and spent it only on the *effector*: PMID 32284604's monocyte-derived
macrophages engraft into the endoneurium, so "the agent never crosses, the cell does" (report 146).

A monocyte in the bloodstream is exposed to the **full plasma concentration** of a SIRPalpha
antagonist, not 0.2% of it. It loads its own SIRPalpha at ``theta_plasma = R/(1+R)`` and then
crosses. **The drug does not have to cross the blood-nerve barrier; the cell carries it across on
its own surface, already bound.** That is brake release whose reach is not a geometry, and it is
built from an agent that exists rather than from a construct that does not -- which is what
separates it from report 148's corrected third horn.

The model
---------
Three mechanisms, combined conservatively.

* **Loading.** ``theta_plasma = C/(C+K_D) = R/(1+R)``, via :func:`l6_effector_reach.occupancy`.
* **Decay.** A loaded complex dissociates at ``k_off``; in per-day units ``lambda = 86400 * k_off``.
  Residence half-life is ``ln2/lambda`` days.
* **Resupply.** Residence times in the pool are exponential with replacement rate ``m`` per day, so
  a cell drawn at random has been resident for ``t ~ Exp(m)`` and carries ``theta_plasma *
  exp(-lambda t)``. The pool mean is the Laplace transform of that density:

      ``f_carried = theta_plasma * m / (m + lambda)``

  Exact, not approximated: no numerical integration and no stipulated residence time.

The composite blocked fraction is taken as ``max(theta_local, f_carried)`` -- **conservative by
construction**. Treating the two as independent would give ``1 - (1-theta_local)(1-f_carried)``,
which is never smaller; it is reported alongside and is not used for any verdict.

The requirement
---------------
The resident bracket floor, 0.3304/day, was measured **under brake release** (Hu5F9-G4), so the
rate available at partial release is modelled as ``0.3304 * blocked_fraction`` -- linear, which is
the conservative reading. The ITAM/ITIM push-pull that sets the phagocytic decision is
zero-order-ultrasensitive in general, and ultrasensitivity can only make a partial release *more*
effective than linear, never less, so the linear form is a lower bound on the arm. Closure needs

      ``blocked_fraction >= GUARDED_BAR_PER_DAY / 0.3304 = 0.2996``

which is **the same 29.96% report 146 computed**, now attached to the quantity it actually governs
(blockade fraction) rather than to the CAR-efficiency transfer report 148 retired as misconceived.

What this does and does not settle
----------------------------------
It settles that the ``0.002`` refusal is not a refusal: the arm's standing depends on ``R``,
``k_off`` and ``m``, and over their brackets it closes across most of the space but not all of it.
The sweeps are therefore reported as PARAMETER_SENSITIVE and the route is **not** moved. What is
removed is a false negative; what is produced is a requirement on three quantities that are finite,
nameable and engineerable, in place of a category refusal.

Mathematical assumptions
------------------------
Mass-action single-site binding at equilibrium for loading and for local occupancy; first-order
dissociation; exponential residence times. No cooperativity, no avidity from bivalent Fc, no
internalisation, no competition from endogenous CD47 for the antagonist (which would lower
``theta`` and is named in :func:`what_breaks_the_blockade_model`). The linear rate-versus-blockade map is
stipulated and labelled.

Limitations
-----------
``R``, ``k_off`` and ``m`` are all swept, not measured. No ``K_D`` for a canine SIRPalpha construct
is in hand -- the same absence :mod:`l6_effector_reach` recorded -- and no canine plasma Cmax for
such an agent is in hand, which is why the model is written in ``R`` and never in nanomolar. The
monocyte replacement rate ``m`` for canine endoneurial macrophages is not measured; PMID 32284604
establishes that engraftment happens, not how fast. Every number in the brackets below is a bracket
choice, and :func:`sweep_plasma_to_kd_ratio` and its siblings report fractions that could have been
0 or 1 and are neither.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access
from canine_onc.escape.l6_effector_reach import occupancy
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_receptor_carrying_effector import (
    RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "CARRIED_ROUTE_PROBE_RATIO",
    "CONSERVATIVE_DISSOCIATION_PER_S",
    "CONSERVATIVE_PLASMA_TO_KD",
    "CONSERVATIVE_REPLACEMENT_PER_DAY",
    "DISSOCIATION_SWEEP_PER_S",
    "PLASMA_TO_KD_SWEEP",
    "REPLACEMENT_SWEEP_PER_DAY",
    "SECONDS_PER_DAY",
    "THE_CELL_LOADS_BEFORE_IT_CROSSES",
    "THE_LINEAR_COEFFICIENT_WAS_NEVER_ADMISSIBLE",
    "BlockadeState",
    "blockade_state",
    "carried_blockade_monte_carlo",
    "carried_fraction",
    "composite_blocked_fraction",
    "decide_carried_blockade",
    "local_occupancy",
    "plasma_loading",
    "report_126_asked_for_a_process_without_a_boundary",
    "required_blocked_fraction",
    "required_plasma_to_kd_ratio",
    "residence_half_life_days",
    "sweep_dissociation_rate",
    "sweep_monocyte_replacement_rate",
    "sweep_plasma_to_kd_ratio",
    "the_carried_blockade_claim",
    "the_carried_route_is_the_minor_contributor",
    "what_breaks_the_blockade_model",
]


#: Seconds in a day, for converting an off-rate into the platform's per-day units.
SECONDS_PER_DAY: float = 86400.0

#: Sweep bracket for ``R = C_plasma / K_D``. The low end (R = 1, plasma at K_D) is a weak binder at
#: a low dose and refuses; the high end is a picomolar binder at antibody-range plasma levels.
#: Engineered high-affinity SIRPalpha variants exist in order to sit high in this bracket.
PLASMA_TO_KD_SWEEP: tuple[float, float] = (1.0, 1.0e6)

#: Sweep bracket for the dissociation rate, per second: from a very slow binder (half-life of
#: days) to a fast one (half-life of minutes).
DISSOCIATION_SWEEP_PER_S: tuple[float, float] = (1.0e-6, 1.0e-2)

#: Sweep bracket for the fraction of the resident pool replaced from circulation per day.
REPLACEMENT_SWEEP_PER_DAY: tuple[float, float] = (0.01, 1.0)

#: Conservative corners, used when one parameter is swept and the others must be held. Each is the
#: refusing end of its own bracket, so a sweep run against them is the pessimistic slice.
CONSERVATIVE_PLASMA_TO_KD: float = PLASMA_TO_KD_SWEEP[0]
CONSERVATIVE_DISSOCIATION_PER_S: float = DISSOCIATION_SWEEP_PER_S[1]
CONSERVATIVE_REPLACEMENT_PER_DAY: float = REPLACEMENT_SWEEP_PER_DAY[0]


THE_LINEAR_COEFFICIENT_WAS_NEVER_ADMISSIBLE: str = (
    "l6_effector_reach.THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM says a blockade arm's "
    "effect tracks fractional occupancy C/(C+K_D), which saturates, that a linear coefficient "
    "'understates it by however far the compartment concentration sits up the binding curve', and "
    "that 'the refusal must not come from there'. cd47_arm.cns_access = 0.002 is a CONCENTRATION "
    "RATIO measured for a caninised anti-CD20 monoclonal. Multiplying a rate by it prices a "
    "cytotoxic, whose kill tracks exposure. For an antagonist the same 0.002 becomes "
    "theta = 0.002R/(1+0.002R), which reaches half occupancy at R = 500 and 90% at R = 4500. The "
    "platform wrote the correct function, named the error, and then refused the arm with the error "
    "for eighteen reports."
)

THE_CELL_LOADS_BEFORE_IT_CROSSES: str = (
    "The barrier bounds the AGENT, not the EFFECTOR. PMID 32284604 establishes monocyte-derived "
    "engraftment into the endoneurium, which report 146 spent as 'the agent never crosses, the "
    "cell does' -- and spent only on recognition. The same sentence applies to the brake. A "
    "monocyte in the bloodstream sees the full plasma concentration of a SIRPalpha antagonist and "
    "loads its own SIRPalpha to theta_plasma = R/(1+R); it then crosses carrying the complex on its "
    "surface. Nothing has to diffuse into the endoneurium. This is reach that is not a geometry, "
    "built from an agent that exists rather than from a construct that does not -- which is what "
    "distinguishes it from report 148's corrected third horn."
)


@dataclass(frozen=True)
class BlockadeState:
    """Blockade achieved in the compartment by the two routes, and whether it meets the bar."""

    plasma_to_kd: float
    dissociation_per_s: float
    replacement_per_day: float
    loading_fraction: float
    local_fraction: float
    carried_fraction: float
    composite_fraction: float
    required_fraction: float

    def __post_init__(self) -> None:
        for label, value in (
            ("plasma_to_kd", self.plasma_to_kd),
            ("dissociation_per_s", self.dissociation_per_s),
            ("replacement_per_day", self.replacement_per_day),
        ):
            if value <= 0.0:
                raise ValueError(f"{label} must be positive")
        for label, value in (
            ("loading_fraction", self.loading_fraction),
            ("local_fraction", self.local_fraction),
            ("carried_fraction", self.carried_fraction),
            ("composite_fraction", self.composite_fraction),
        ):
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{label} must lie in [0, 1]")

    @property
    def meets_the_bar(self) -> bool:
        """Whether the conservative composite blockade reaches the required fraction."""
        return self.composite_fraction >= self.required_fraction

    @property
    def rate_per_day(self) -> float:
        """Rate available at this blockade, on the conservative linear map."""
        return RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0] * self.composite_fraction

    @property
    def independent_combination_fraction(self) -> float:
        """The optimistic combination, reported but never used for a verdict."""
        return 1.0 - (1.0 - self.local_fraction) * (1.0 - self.carried_fraction)


# ---------------------------------------------------------------------------
# The requirement, from numbers the platform already owns
# ---------------------------------------------------------------------------


def required_blocked_fraction() -> float:
    """``guarded_bar / bracket_floor``: the share of the brake that must come off.

    0.2996 -- numerically the same requirement report 146 derived, now attached to the quantity it
    governs. Neither number is re-declared here: both are imported from their owners.
    """
    return GUARDED_BAR_PER_DAY / RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]


def required_plasma_to_kd_ratio(target_occupancy: float) -> float:
    """Invert ``theta = aR/(1+aR)`` for ``R``, with ``a`` read from the arm that owns it."""
    if not 0.0 < target_occupancy < 1.0:
        raise ValueError("target occupancy must lie strictly in (0, 1)")
    access = cd47_arm_cns_access()
    return target_occupancy / (access * (1.0 - target_occupancy))


# ---------------------------------------------------------------------------
# The three mechanisms
# ---------------------------------------------------------------------------


def plasma_loading(plasma_to_kd: float) -> float:
    """``theta_plasma = R/(1+R)``: occupancy a monocyte reaches in circulation."""
    if plasma_to_kd <= 0.0:
        raise ValueError("plasma-to-K_D ratio must be positive")
    return occupancy(plasma_to_kd, 1.0)


def local_occupancy(plasma_to_kd: float) -> float:
    """``theta_local = aR/(1+aR)``: equilibrium occupancy of whatever penetrates."""
    if plasma_to_kd <= 0.0:
        raise ValueError("plasma-to-K_D ratio must be positive")
    return occupancy(cd47_arm_cns_access() * plasma_to_kd, 1.0)


def residence_half_life_days(dissociation_per_s: float) -> float:
    """``ln2 / lambda`` with ``lambda = 86400 * k_off``: how long a loaded complex lasts."""
    if dissociation_per_s <= 0.0:
        raise ValueError("dissociation rate must be positive")
    return math.log(2.0) / (SECONDS_PER_DAY * dissociation_per_s)


def carried_fraction(
    plasma_to_kd: float, dissociation_per_s: float, replacement_per_day: float
) -> float:
    """``theta_plasma * m/(m+lambda)``: pool-mean blockade carried in by engrafting cells.

    Exact. Residence times are exponential with rate ``m``, a cell resident for ``t`` carries
    ``theta_plasma * exp(-lambda t)``, and the pool mean is the Laplace transform of ``Exp(m)``
    evaluated at ``lambda`` -- no numerical integration and no stipulated residence time.
    """
    if replacement_per_day <= 0.0:
        raise ValueError("replacement rate must be positive")
    decay_per_day = SECONDS_PER_DAY * dissociation_per_s
    return plasma_loading(plasma_to_kd) * replacement_per_day / (replacement_per_day + decay_per_day)


def composite_blocked_fraction(
    plasma_to_kd: float, dissociation_per_s: float, replacement_per_day: float
) -> float:
    """``max(theta_local, f_carried)`` -- conservative, not additive."""
    return max(
        local_occupancy(plasma_to_kd),
        carried_fraction(plasma_to_kd, dissociation_per_s, replacement_per_day),
    )


def blockade_state(
    *,
    plasma_to_kd: float = CONSERVATIVE_PLASMA_TO_KD,
    dissociation_per_s: float = CONSERVATIVE_DISSOCIATION_PER_S,
    replacement_per_day: float = CONSERVATIVE_REPLACEMENT_PER_DAY,
) -> BlockadeState:
    """Assemble the blockade state at one point in the three-parameter space."""
    return BlockadeState(
        plasma_to_kd=plasma_to_kd,
        dissociation_per_s=dissociation_per_s,
        replacement_per_day=replacement_per_day,
        loading_fraction=plasma_loading(plasma_to_kd),
        local_fraction=local_occupancy(plasma_to_kd),
        carried_fraction=carried_fraction(
            plasma_to_kd, dissociation_per_s, replacement_per_day
        ),
        composite_fraction=composite_blocked_fraction(
            plasma_to_kd, dissociation_per_s, replacement_per_day
        ),
        required_fraction=required_blocked_fraction(),
    )


# ---------------------------------------------------------------------------
# Sweeps: one parameter at a time, the others at their refusing corners
# ---------------------------------------------------------------------------


def _closes_at_ratio(plasma_to_kd: float) -> bool:
    return blockade_state(plasma_to_kd=plasma_to_kd).meets_the_bar


#: The ratio at which the LOCAL route alone falls just short, so the carried route must do the
#: work. Local occupancy equals the required fraction at R = 213.9, so 150 sits below it: at this
#: ratio theta_local = 0.2308 against a requirement of 0.2996. Sweeping k_off or m at a ratio where
#: the local route already closes would measure nothing -- the rule report 150 stated and this
#: module applies to itself.
CARRIED_ROUTE_PROBE_RATIO: float = 150.0


def _closes_at_dissociation(dissociation_per_s: float) -> bool:
    return blockade_state(
        plasma_to_kd=CARRIED_ROUTE_PROBE_RATIO,
        dissociation_per_s=dissociation_per_s,
        replacement_per_day=REPLACEMENT_SWEEP_PER_DAY[1],
    ).meets_the_bar


def _closes_at_replacement(replacement_per_day: float) -> bool:
    return blockade_state(
        plasma_to_kd=CARRIED_ROUTE_PROBE_RATIO,
        dissociation_per_s=1.0e-5,
        replacement_per_day=replacement_per_day,
    ).meets_the_bar


def sweep_plasma_to_kd_ratio(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep ``R`` with the off-rate and replacement rate at their refusing corners."""
    lo, hi = PLASMA_TO_KD_SWEEP
    return sweep(
        "plasma concentration as a multiple of K_D (dose and affinity, collapsed)",
        lo,
        hi,
        _closes_at_ratio,
        n=n,
        seed=seed,
        contingent_on=(
            "k_off at 1e-2/s and replacement at 0.01/day, the refusing corners of both",
            "a linear rate-versus-blockade map, which ultrasensitivity can only improve",
            "the 0.3304/day bracket floor as the rate available at full brake release",
        ),
    )


def sweep_dissociation_rate(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep ``k_off`` at a ratio where the local route cannot close, so this tests the carried one."""
    lo, hi = DISSOCIATION_SWEEP_PER_S
    return sweep(
        "antagonist dissociation rate from SIRPalpha, per second",
        lo,
        hi,
        _closes_at_dissociation,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "R = 150, deliberately BELOW the 213.9 at which the local route closes unaided, "
                "so this sweep tests the carried route rather than measuring nothing"
            ),
            (
                "replacement at 1.0/day, the favourable corner, because the question here is "
                "whether any off-rate lets the carried route close at all"
            ),
        ),
    )


def sweep_monocyte_replacement_rate(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the replacement rate at a ratio where the local route cannot close unaided."""
    lo, hi = REPLACEMENT_SWEEP_PER_DAY
    return sweep(
        "fraction of the resident endoneurial pool replaced from circulation per day",
        lo,
        hi,
        _closes_at_replacement,
        n=n,
        seed=seed,
        contingent_on=(
            "R = 150, below the ratio at which the local route closes unaided",
            "k_off at 1e-5/s, a complex half-life of 19.25 h",
        ),
    )


@lru_cache(maxsize=8)
def carried_blockade_monte_carlo(*, n: int = 20000, seed: int = 0) -> dict[str, object]:
    """Log-uniform Monte Carlo over all three parameters at once.

    The single-parameter sweeps each hold two parameters at refusing corners, which is the
    pessimistic slice and answers "is there a corner that refuses". This answers the different
    question the directive asks: over the whole declared space, what share closes. Both are
    reported; neither is a measurement, because all three brackets are choices.
    """
    rng = random.Random(seed)
    brackets = (PLASMA_TO_KD_SWEEP, DISSOCIATION_SWEEP_PER_S, REPLACEMENT_SWEEP_PER_DAY)
    logs = tuple((math.log10(lo), math.log10(hi)) for lo, hi in brackets)
    closed = 0
    carried_wins = 0
    for _ in range(n):
        ratio, koff, repl = (10.0 ** rng.uniform(lo, hi) for lo, hi in logs)
        state = blockade_state(
            plasma_to_kd=ratio, dissociation_per_s=koff, replacement_per_day=repl
        )
        if state.meets_the_bar:
            closed += 1
            if state.carried_fraction > state.local_fraction:
                carried_wins += 1
    return {
        "samples": n,
        "seed": seed,
        "closed_fraction": closed / n,
        "closed_count": closed,
        "closures_where_the_carried_route_dominates": carried_wins,
        "carried_route_share_of_closures": (carried_wins / closed) if closed else 0.0,
        "required_blocked_fraction": required_blocked_fraction(),
        "brackets": {
            "plasma_to_kd": PLASMA_TO_KD_SWEEP,
            "dissociation_per_s": DISSOCIATION_SWEEP_PER_S,
            "replacement_per_day": REPLACEMENT_SWEEP_PER_DAY,
        },
        "this_is_a_measure_of_the_brackets": (
            "a log-uniform fraction over three chosen brackets is not a probability that the arm "
            "works. It is reported because the brackets could have returned 0 or 1 and returned "
            "neither, which is what makes the parameters worth naming"
        ),
    }


# ---------------------------------------------------------------------------
# Structure, honesty, decision
# ---------------------------------------------------------------------------


def the_carried_route_is_the_minor_contributor() -> dict[str, object]:
    """A negative result about this report's own idea, recorded because it is one.

    The carried route -- a monocyte loading at full plasma concentration and engrafting with the
    complex still bound -- was the mechanism this report set out to build, because it is the one
    that answers report 126's corollary most directly. Over the declared brackets it is **not** what
    rescues the term. The reason is a rate mismatch the model makes explicit: the decay rate
    ``lambda = 86400 * k_off`` is in per-day units of order 0.09 to 864, while the replacement rate
    ``m`` spans 0.01 to 1 per day. ``m/(m+lambda)`` is therefore small unless the off-rate sits at
    the very slow end *and* replacement at the fast end.

    What rescues the term is the duller point: ``0.002`` of a plasma concentration, converted
    saturably instead of linearly, is high occupancy whenever the binder is tight. The carried route
    is real, is mechanistically sound, and is a minor contributor. Reporting it as the headline
    would misrepresent which part of the model does the work.
    """
    joint = carried_blockade_monte_carlo()
    decay_lo = SECONDS_PER_DAY * DISSOCIATION_SWEEP_PER_S[0]
    decay_hi = SECONDS_PER_DAY * DISSOCIATION_SWEEP_PER_S[1]
    return {
        "hypothesis": (
            "the engrafting monocyte carries the brake release across the barrier, making this a "
            "reach that is not a geometry"
        ),
        "mechanistically_sound": True,
        "share_of_closures_where_it_dominates": round(
            float(joint["carried_route_share_of_closures"]), 4
        ),
        "decay_rate_span_per_day": (decay_lo, decay_hi),
        "replacement_rate_span_per_day": REPLACEMENT_SWEEP_PER_DAY,
        "why_it_is_minor": (
            "complex decay outruns pool replacement over most of the declared space: lambda spans "
            f"{decay_lo:.3g} to {decay_hi:.3g} per day against m of "
            f"{REPLACEMENT_SWEEP_PER_DAY[0]} to {REPLACEMENT_SWEEP_PER_DAY[1]} per day, so "
            "m/(m+lambda) is small unless the off-rate is at its slowest and replacement at its "
            "fastest"
        ),
        "what_actually_rescues_the_term": (
            "saturable conversion of the existing 0.002 coefficient. The local equilibrium route "
            "carries the great majority of closures, which is the platform's own stated correction "
            "rather than a new mechanism"
        ),
        "recorded_as_a_negative_result": True,
    }


def report_126_asked_for_a_process_without_a_boundary() -> dict[str, object]:
    """Check this arm against the corollary that refused the whole delivery class."""
    return {
        "corollary": (
            "L6 'can only be closed by an arm whose reach is not a geometry -- one carried to "
            "every cell by a process without a boundary' (report 126)"
        ),
        "is_this_arm_a_delivery_geometry": False,
        "why_not": (
            "the agent is not infused into the compartment and its reach is not a covered volume. "
            "The carried route's reach is the circulation, which touches every monocyte, and the "
            "delivery step is cellular engraftment, which has no catheter geometry. The local "
            "route is a bulk equilibrium, not a coverage fraction: whatever penetrates occupies "
            "receptors everywhere the interstitium reaches, to a depth set by R and not by radius"
        ),
        "does_it_improve_the_delivery_coefficient": False,
        "what_it_changes_instead": (
            "how the EXISTING coefficient is converted into an effect: saturably, as the platform's "
            "own note requires, rather than linearly"
        ),
        "construct_required": None,
        "contrast_with_report_148s_third_horn": (
            "that arm needs an engrafting effector with its SIRPalpha genetically disrupted. "
            "Report 154 corrects what stood here: the mechanism is demonstrated in vivo in nerve "
            "(PMID 31883525, SIRPalpha-/- macrophages phagocytose significantly more, with faster "
            "debris removal and functional recovery); what it lacks is a translational vehicle. "
            "This arm needs an antagonist in the circulation, which is the agent PMID 27856424 "
            "already used"
        ),
    }


def what_breaks_the_blockade_model() -> tuple[str, ...]:
    """Named failure modes. Each would lower the blockade actually achieved."""
    return (
        (
            "Antagonist sink. Endogenous CD47 is expressed on every cell, including erythrocytes, "
            "and competes for a SIRPalpha-directed agent -- or, for a CD47-directed agent, is "
            "itself the sink. A large antigen sink lowers free plasma concentration and so lowers "
            "R. The model takes R as given and does not derive it from dose."
        ),
        (
            "Receptor turnover. SIRPalpha synthesised after a cell crosses is unblocked, which the "
            "carried route does not cover. This is a second decay channel in series with k_off and "
            "would reduce f_carried below the value computed here."
        ),
        (
            "Internalisation of the complex may remove the receptor rather than merely block it, "
            "which helps, or recycle it unbound, which hurts. The direction is not established, so "
            "neither is claimed."
        ),
        (
            "The linear rate-versus-blockade map is stipulated. Ultrasensitivity in the ITAM/ITIM "
            "push-pull makes partial release more effective than linear, so the stipulation is "
            "conservative -- but a threshold ABOVE the achieved blockade would make it worthless "
            "rather than conservative, and no threshold has been measured."
        ),
        (
            "max(theta_local, f_carried) assumes the better route alone must meet the bar. That is "
            "deliberately conservative; it is also wrong in the other direction if the two routes "
            "interfere, for instance if carried complex is stripped on transit."
        ),
        (
            "Nothing here measures R, k_off or m. No K_D for a canine SIRPalpha construct is in "
            "hand, no canine plasma Cmax for such an agent is in hand, and PMID 32284604 "
            "establishes that engraftment happens and not how fast."
        ),
    )


def decide_carried_blockade() -> dict[str, object]:
    """Decide what this arm moves. It removes a false refusal; it does not close the route."""
    conservative = blockade_state()
    optimistic = blockade_state(
        plasma_to_kd=1.0e5, dissociation_per_s=1.0e-5, replacement_per_day=0.5
    )
    joint = carried_blockade_monte_carlo()
    return {
        "required_blocked_fraction": round(required_blocked_fraction(), 6),
        "cns_access_as_a_concentration_ratio": cd47_arm_cns_access(),
        "ratio_for_half_local_occupancy": round(required_plasma_to_kd_ratio(0.5), 1),
        "ratio_for_the_required_fraction": round(
            required_plasma_to_kd_ratio(required_blocked_fraction()), 1
        ),
        "conservative_corner_blocked_fraction": round(conservative.composite_fraction, 6),
        "conservative_corner_closes": conservative.meets_the_bar,
        "favourable_corner_blocked_fraction": round(optimistic.composite_fraction, 6),
        "favourable_corner_closes": optimistic.meets_the_bar,
        "joint_closed_fraction": joint["closed_fraction"],
        "carried_route_share_of_closures": round(
            float(joint["carried_route_share_of_closures"]), 4
        ),
        "the_linear_refusal_is_withdrawn": True,
        "route_verdict": "PARTIAL",
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_moved": (
            "the refusal. The brake term was refused by multiplying a rate by a concentration "
            "ratio, which the platform's own note rules inadmissible for a blockade agent. "
            "Converted saturably, the compartment's blockade depends on R; and a second route "
            "exists in which the monocyte loads at full plasma concentration and carries the "
            "complex across, needing no construct. Both are reach without a geometry, which is "
            "what report 126's corollary demanded."
        ),
        "what_did_not_move": (
            "R, k_off and m are all unmeasured, the sweeps are parameter-sensitive rather than "
            "unanimous, and the rate-versus-blockade map is stipulated. The term is now a "
            "requirement on three finite engineerable quantities instead of a category refusal, "
            "which is a different thing from being closed."
        ),
    }


@lru_cache(maxsize=1)
def the_carried_blockade_claim() -> Claim:
    """The gradeable claim: the linear refusal is inadmissible, and a carried route exists."""
    decision = decide_carried_blockade()
    return Claim(
        name="the brake term's linear refusal is inadmissible and a carried route exists",
        statement=(
            "L6's remaining term was refused by multiplying a phagocytic rate by "
            f"cns_access = {cd47_arm_cns_access()}, a concentration ratio measured for a caninised "
            "anti-CD20 monoclonal. l6_effector_reach.THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_"
            "BLOCKADE_ARM already rules that conversion inadmissible for a blockade agent and "
            "states that 'the refusal must not come from there'. Converted saturably, compartment "
            "occupancy is aR/(1+aR) and reaches the required "
            f"{decision['required_blocked_fraction']} fraction at R = "
            f"{decision['ratio_for_the_required_fraction']}. Separately, a monocyte in the "
            "circulation loads its own SIRPalpha at full plasma concentration and engrafts into "
            "the endoneurium (PMID 32284604), carrying the complex across: pool-mean blockade is "
            "theta_plasma * m/(m+lambda), exact for exponential residence. Neither route is a "
            "delivery geometry, which is what report 126's corollary requires, and neither needs a "
            "construct that does not exist. Over the three declared brackets the joint Monte Carlo "
            f"closes in {decision['joint_closed_fraction']} of samples, with the carried route "
            f"dominating {decision['carried_route_share_of_closures']} of closures. This withdraws "
            "a refusal; it does not close the route, because R, k_off and m are unmeasured and the "
            "rate-versus-blockade map is stipulated."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "mass-action single-site binding and first-order dissociation, over "
                "cd47_arm.cns_access (PMID 27856424 arm, anti-CD20 barrier penetration) and the "
                "0.3304/day resident bracket floor; monocyte engraftment from PMID 32284604"
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "a linear map from blockade fraction to phagocytic rate, conservative "
                    "because ITAM/ITIM ultrasensitivity can only make partial release more "
                    "effective"
                ),
                (
                    "max(theta_local, f_carried) rather than an independent combination, so the "
                    "better single route must meet the bar unaided"
                ),
                "three swept brackets for R, k_off and m, none of them measured",
            ),
            note=(
                "The arithmetic is exact and the brackets are choices. The joint fraction is a "
                "measure of the brackets, not a probability the arm works, and is reported because "
                "the brackets could have returned 0 or 1 and returned neither."
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "report-151", "refusal-withdrawn"),
    )
