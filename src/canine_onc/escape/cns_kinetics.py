"""CNS penetration is not an assumed fraction -- it is an AUC ratio with a closed form.

The placeholder this replaces
-----------------------------
Report 036 decided L6 (the CNS sanctuary) at an assumed delivered penetration of ``phi = 0.40``
and reported the pivot as *"the compartment closes only once systemic kill reaches 0.225/day
(= bar/phi)"*. ``regimen_margin`` meanwhile prices a CNS-penetrant nitrosourea at ``~0.50`` and
a glucocorticoid at ``~0.40``. Those are three different numbers for the same quantity, none of
them derived, and the route's verdict moves with whichever is picked. That is a placeholder, not
a model.

``phi`` is not an opinion. For a two-compartment system it is the unbound brain-to-plasma AUC
ratio, and mass balance fixes it exactly.

The derivation
--------------
Let the brain compartment exchange with plasma by passive permeation with permeability-surface
product ``PS``, and let the drug decompose at rate ``k_dec`` (for a nitrosourea this is
spontaneous chemical hydrolysis, so it proceeds at the SAME rate in both compartments). Writing
the brain mass balance and integrating from ``t = 0`` to ``t = inf``, with
``C_b(0) = C_b(inf) = 0``:

    0 = (PS/V_b) * (AUC_p - AUC_b) - k_dec * AUC_b

    =>  phi = AUC_b / AUC_p = 1 / (1 + k_dec * tau_eq),     tau_eq = V_b / PS

So penetration is governed by ONE dimensionless group, ``k_dec * tau_eq`` -- the ratio of the
brain equilibration time to the drug's chemical lifetime. Three consequences follow immediately,
and none of them is visible in an assumed fraction:

1. **Spontaneous decomposition does not cancel.** It is tempting to argue that because
   hydrolysis proceeds equally in plasma and brain it cannot change the ratio. It does, because
   drug that enters the brain decomposes there before the gradient equilibrates. The loss is
   governed by the product, not by ``k_dec`` alone.
2. **Lipophilicity enters only through tau_eq.** A highly permeable molecule has a small
   ``tau_eq`` and ``phi -> 1`` whatever its chemical lifetime. This is why the nitrosoureas are
   the alkylators used in human intracranial disease, and it is the same molecular property that
   closes L1 for them -- not being an efflux substrate -- appearing on a second route.
3. **Efflux, not polarity, is the thing to ask about.** ``PS`` here is the NET permeability. An
   active efflux transporter subtracts from it directly and is the one mechanism that can drive
   ``phi`` to the ~0.002 that ``regimen_margin`` prices for an antibody.

What this module does and does not settle
------------------------------------------
It settles the FORM: a single brain-to-plasma AUC study measures ``phi`` directly, and in its
absence ``phi`` is bounded by two kinetic parameters with units rather than by taste. It does
NOT supply canine values for either parameter -- no canine nitrosourea brain-penetration study
is cited by this platform -- so both are swept, and the verdict is read from the sweep.

Honesty note on the direction of the error
-------------------------------------------
Every term omitted here is generous to the therapy: no active efflux, no brain-specific
metabolism, no protein-binding asymmetry, and instantaneous mixing within each compartment. The
derived ``phi`` is therefore a CEILING, and any verdict resting on it is capped the same way
report 041 caps its effector transfer.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import RobustnessResult, sweep


def the_pivot_is_the_quotient() -> dict[str, object]:
    """That the owned pivot equals ``bar / phi``, so the literal cannot drift from its derivation.

    Report 119's detector found 0.225/day stated in four modules' prose and copied as a bare
    literal into three, owned by no constant. It is not a free number: it is the bar divided by
    the penetration report 036 assumed. This records the identity next to the constant.
    """
    quotient = _BAR / REPORT_036_ASSUMED_PENETRATION
    return {
        "owned_value": L6_PIVOT_PER_DAY,
        "quotient": quotient,
        "agree": abs(L6_PIVOT_PER_DAY - quotient) < 1e-12,
        "note": (
            "phi = 0.40 is report 036's ASSUMPTION, which this module exists to replace. The "
            "pivot is owned so it cannot drift, not endorsed."
        ),
    }


__all__ = [
    "BRAIN_EQUILIBRATION_MINUTES",
    "DECOMPOSITION_HALF_LIFE_MINUTES",
    "L6_PIVOT_PER_DAY",
    "REPORT_036_ASSUMED_PENETRATION",
    "CnsPenetration",
    "cns_penetration",
    "l6_kinetic_ledger",
    "penetration_fraction",
    "pivot_equilibration_minutes",
    "required_penetration",
    "sweep_cns_penetration",
    "the_pivot_is_the_quotient",
]

_BAR = 0.090
"""The canine lymphoma growth bar, as every other lymphoma module here prices it."""

BACKBONE_KILL_SWEEP: tuple[float, float] = (0.090, 0.270)
"""Systemic-kill sweep for the routes that price one agent: the bar to the best SINGLE agent.

**Mislabelling corrected in report 108.** This string used to read "the designed program's
systemic-kill sweep", which it is not and never was. Its top, 0.270/day, is verdinexor alone --
the best single agent in ``program_simulation.ARM_TABLE`` -- while the same table's seven arms sum
to 0.635/day at ``momp_retention = 0.50`` and 1.030/day at 1.00. Report 084 found the gap and
named it correctly ("BACKBONE_KILL_SWEEP tops at the best single agent"); the docstring was never
brought into line, so a reader taking it at its word would believe four routes are decided against
the whole program when they are decided against one agent. The VALUES are right for what they
are; only the description was wrong. Reports 084 and 108 inventory which routes this affects.

Also note this constant is DEFINED THREE TIMES with identical values -- here, in
``l6_measured_population`` and in ``lymphoma_closure_program``. Consolidating it touches many
modules and is recorded in LIMITATIONS.md rather than done in passing.
"""

#: The delivered penetration report 036 assumed, and the systemic-kill pivot it implies
#: (``bar / phi`` = 0.090 / 0.40). Report 119 gave the pivot an owner: four modules stated it in
#: prose and three hard-coded it as a bare literal -- one of them spelled ``0.2250`` -- while no
#: constant anywhere held it. The value here is the quotient, kept literal so that the figure the
#: reports quote is bit-exact; ``the_pivot_is_the_quotient`` checks the two agree.
REPORT_036_ASSUMED_PENETRATION: float = 0.40
L6_PIVOT_PER_DAY: float = 0.225

BRAIN_EQUILIBRATION_MINUTES: tuple[float, float] = (1.0, 60.0)
"""``tau_eq = V_b / PS``, the brain equilibration time constant. Swept; ASSUMED.

No canine nitrosourea brain-penetration study is cited by this platform. The range spans a
highly permeable lipophilic small molecule (minutes) to a sluggishly equilibrating one (an
hour). It is the dominant term in the dimensionless group, which is why it is reported as the
pivot rather than buried.
"""

DECOMPOSITION_HALF_LIFE_MINUTES: tuple[float, float] = (10.0, 120.0)
"""Chemical half-life of the nitrosourea at physiological pH and temperature. Swept; ASSUMED.

Chloroethylnitrosoureas decompose spontaneously rather than enzymatically, which is why the
same rate is applied to both compartments. No specific canine or buffer measurement is asserted
here; the range is swept and the result is reported across it.
"""


def penetration_fraction(tau_eq_minutes: float, half_life_minutes: float) -> float:
    """``phi = 1/(1 + k_dec * tau_eq)`` -- the unbound brain-to-plasma AUC ratio."""
    if tau_eq_minutes <= 0:
        raise ValueError("equilibration time constant must be positive")
    if half_life_minutes <= 0:
        raise ValueError("decomposition half-life must be positive")
    k_dec = math.log(2.0) / half_life_minutes
    return 1.0 / (1.0 + k_dec * tau_eq_minutes)


def required_penetration(systemic_kill_per_day: float, bar: float = _BAR) -> float:
    """``phi`` needed for the sanctuary to clear the bar at a given systemic kill.

    Returns a value above 1.0 when no penetration suffices, which is a more useful statement
    than "open": it says the route is limited by the systemic arm, not by the barrier.
    """
    if systemic_kill_per_day <= 0:
        raise ValueError("systemic kill must be positive")
    return bar / systemic_kill_per_day


def pivot_equilibration_minutes(
    required_phi: float, half_life_minutes: float
) -> float:
    """The slowest equilibration still delivering ``required_phi``. Closed form, not searched."""
    if not 0.0 < required_phi <= 1.0:
        raise ValueError("required penetration must lie in (0, 1]")
    k_dec = math.log(2.0) / half_life_minutes
    return (1.0 / required_phi - 1.0) / k_dec


@dataclass(frozen=True)
class CnsPenetration:
    """The derived penetration bracket and what it implies for the sanctuary route."""

    phi_bracket: tuple[float, float]
    dimensionless_group: tuple[float, float]
    required_phi_bracket: tuple[float, float]
    pivot_tau_eq_minutes: float
    status: str
    sweep_verdict: str

    @property
    def phi_is_a_ceiling(self) -> bool:
        """Every omitted term (efflux, brain metabolism, binding asymmetry) inflates phi."""
        return True


def cns_penetration() -> CnsPenetration:
    """``phi`` across both swept kinetic parameters, read against L6's own requirement."""
    tau_lo, tau_hi = BRAIN_EQUILIBRATION_MINUTES
    t_lo, t_hi = DECOMPOSITION_HALF_LIFE_MINUTES
    # Worst corner: slow equilibration against a short chemical lifetime.
    phi_lo = penetration_fraction(tau_hi, t_lo)
    phi_hi = penetration_fraction(tau_lo, t_hi)
    k_lo, k_hi = math.log(2.0) / t_hi, math.log(2.0) / t_lo
    kill_lo, kill_hi = BACKBONE_KILL_SWEEP
    res = sweep_cns_penetration()
    return CnsPenetration(
        phi_bracket=(phi_lo, phi_hi),
        dimensionless_group=(k_lo * tau_lo, k_hi * tau_hi),
        required_phi_bracket=(required_penetration(kill_hi), required_penetration(kill_lo)),
        pivot_tau_eq_minutes=pivot_equilibration_minutes(
            required_penetration(kill_hi), t_lo
        ),
        status={
            "ROBUSTLY_CLOSED": "PARTIAL",  # capped: phi is a ceiling (see module docstring)
            "PARAMETER_SENSITIVE": "PARTIAL",
            "ROBUSTLY_OPEN": "OPEN",
        }[res.verdict.name],
        sweep_verdict=res.verdict.name,
    )


def sweep_cns_penetration(*, n: int = 2000) -> RobustnessResult:
    """Across equilibration times, does the derived phi meet the requirement at the sweep TOP?

    The requirement is read at the top of the designed backbone's kill sweep, which is the only
    place L6 can close at all -- at the sweep floor the backbone sits exactly at the bar and has
    no margin to lose to any barrier, so no penetration whatever suffices. Sweeping the
    equilibration time at the pessimistic chemical lifetime isolates the barrier's contribution
    from the backbone's.
    """
    tau_lo, tau_hi = BRAIN_EQUILIBRATION_MINUTES
    t_worst = DECOMPOSITION_HALF_LIFE_MINUTES[0]
    needed = required_penetration(BACKBONE_KILL_SWEEP[1])
    return sweep(
        "brain equilibration time constant tau_eq (minutes)", tau_lo, tau_hi,
        lambda tau: penetration_fraction(tau, t_worst) >= needed, n=n,
        contingent_on=(
            "two-compartment mass balance with passive symmetric permeation",
            "no active efflux and no brain-specific metabolism",
            "systemic kill at the TOP of the designed backbone sweep",
        ),
    )


def l6_kinetic_ledger() -> dict:
    """L6 decided by a derived AUC ratio rather than by an assumed penetration fraction."""
    pen = cns_penetration()
    kill_lo, kill_hi = BACKBONE_KILL_SWEEP
    phi_lo, phi_hi = pen.phi_bracket
    return {
        "route": "L6",
        "model": "two-compartment mass balance; phi = 1/(1 + k_dec*tau_eq)",
        "replaces": (
            "three mutually inconsistent assumed penetrations for the same quantity -- 0.40 in "
            "lymphoma_closure_program's L6 decision, ~0.50 for a CNS-penetrant nitrosourea and "
            "~0.40 for a glucocorticoid in regimen_margin. None was derived, and the verdict "
            "moved with whichever was picked"
        ),
        "phi_bracket": pen.phi_bracket,
        "dimensionless_group_k_dec_tau": pen.dimensionless_group,
        "required_phi_bracket": pen.required_phi_bracket,
        "pivot_tau_eq_minutes": pen.pivot_tau_eq_minutes,
        "sweep_verdict": pen.sweep_verdict,
        "status": pen.status,
        "mechanism": (
            "a lipophilic nitrosourea that is not an efflux substrate equilibrates with brain "
            "by passive transcellular permeation, so its unbound brain:plasma AUC ratio is set "
            "by one dimensionless group -- the brain equilibration time against the drug's "
            "chemical lifetime. The same molecular property that closes L1 for this class "
            "(not being effluxed) is what sets its penetration, which is why one agent serves "
            "two routes"
        ),
        "why_it_is_still_not_closed": (
            f"two reasons, and the second is the binding one. (1) phi is a CEILING: every term "
            f"omitted -- active efflux, brain-specific metabolism, protein-binding asymmetry -- "
            f"reduces it, so the derived {phi_lo:.3f}-{phi_hi:.3f} bounds the real value from "
            f"above and a verdict resting on it is capped at PARTIAL exactly as report 041 caps "
            f"its effector transfer. (2) The requirement is bar/systemic kill, which is "
            f"{pen.required_phi_bracket[0]:.3f} at the top of the backbone sweep "
            f"({kill_hi:.3f}/day) and {pen.required_phi_bracket[1]:.3f} at its floor "
            f"({kill_lo:.3f}/day) -- that floor is the bar itself, where the backbone has no "
            f"margin to lose to ANY barrier and no penetration whatever suffices. So L6 "
            f"remains a BACKBONE question wearing a barrier's clothing, which is what report "
            f"036 found and what this model confirms from a different direction"
        ),
        "what_one_study_settles": (
            "a single canine brain-to-plasma unbound AUC ratio for the nitrosourea arm. That "
            "measures phi directly and retires both swept parameters at once, because the model "
            "needs them only to predict the ratio it would report"
        ),
        "claim": Claim(
            name="unbound brain-to-plasma AUC ratio of the nitrosourea arm",
            statement=(
                f"Two-compartment mass balance gives phi = 1/(1 + k_dec*tau_eq) exactly, with "
                f"no free parameters beyond the two rates. Across an equilibration time of "
                f"{BRAIN_EQUILIBRATION_MINUTES[0]:.0f}-{BRAIN_EQUILIBRATION_MINUTES[1]:.0f} min "
                f"and a chemical half-life of {DECOMPOSITION_HALF_LIFE_MINUTES[0]:.0f}-"
                f"{DECOMPOSITION_HALF_LIFE_MINUTES[1]:.0f} min, phi = {phi_lo:.3f}-{phi_hi:.3f} "
                f"-- a range that CONTAINS the 0.40 and 0.50 this platform had been assuming, "
                f"but now with a mechanism, a unit-bearing pivot (equilibration slower than "
                f"{pen.pivot_tau_eq_minutes:.1f} min fails the requirement at the sweep top) and "
                f"a stated direction of error. Spontaneous decomposition does NOT cancel between "
                f"compartments: drug entering the brain decomposes there before the gradient "
                f"equilibrates, and the loss is governed by the product k_dec*tau_eq, which "
                f"spans {pen.dimensionless_group[0]:.4f}-{pen.dimensionless_group[1]:.3f} here."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source="derivation:two-compartment-AUC-mass-balance",
                note=(
                    "DERIVED from mass balance, which is exact; the two rate constants are NOT "
                    "measured in dogs for this agent and are swept. Every omitted term is "
                    "generous to the therapy (no efflux, no brain metabolism, no binding "
                    "asymmetry, instantaneous intra-compartment mixing), so phi is a ceiling "
                    "and any verdict resting on it is capped at PARTIAL. The model's value is "
                    "that it replaces three inconsistent assumed fractions with one expression "
                    "and names the single study that retires it."
                ),
            ),
        ),
    }
