"""L6, report 203: a second cellular effector, composed, and the reach floor it leaves.

Report 202 left L6 with two unmet conjuncts, one of which -- magnitude -- is short by a margin
small enough to be worth composing against rather than refusing again. This module composes the
one arm class the repository has that is mechanistically independent of the resident phagocyte and
is not a delivery arm, and reports the single quantity that remains.

What is actually short
----------------------
Report 197's corrected arm is short in the *resident effector rate* ``r``, not in a compartment
kill: at the recruitment-competent genotype's worst measured effector-to-target ratio it supplies
0.448998/day against a required 0.498796/day. That is the 0.9002x of report 202. Inverting report
141's operator at the measured marked fraction gives the shortfall in the form a second arm can
actually fill.

The second effector enters as a growth offset, not as more ``r``
----------------------------------------------------------------
This is the mechanical point the composition turns on. Canine NK and cytokine-induced killer cells
recognise by **missing-self and non-MHC-restricted** cues, not by the ecto-calreticulin mark, so
they act on the whole compartment population rather than on the marked fraction. The operator
therefore gains a factor rather than a larger ``r``::

    multiplier = [(1 - p) + p * exp(-r * dt)] * exp(-q * dt) * exp(g * dt)

A marking-independent rate ``q`` is algebraically a reduction in the net growth the cycle has to
overcome. Report 142 priced that axis as *marked-fraction headroom* and found 0.1967 of it; this
module asks the different question -- what ``q`` closes the operator at the **measured** ``p`` and
report 197's ``r`` -- and the answer sits well inside report 142's headroom, so the two results
agree rather than compete.

The number
----------
At ``p = 0.24`` (report 190, the highest marked fraction anywhere without a transfection),
``r = 0.448998/day`` and the margin-guarded bar, the required marking-independent rate is
**0.008182/day** -- 8.26% of the guarded bar. Over the canine NK trial's own seven-day dosing
interval (PMID 38631708) that is a per-cycle kill fraction of **5.57%**, and against the lowest
canine cytotoxicity figure in the package (61.5% for CIK at 10:1, PMID 42526683) it is an
endoneurial reach of **9.05%**. The floor runs from **1.33%** at a daily infusion to **17.60%** at
a fortnightly one: a longer interval is the harder end, because the same per-cycle fraction has to
cover more regrowth, so the joint pessimistic corner is the fortnightly one and not the daily one.

Why the joint corner is legitimate here
---------------------------------------
Report 197 named a defect class this module could have walked into: a product of independent
brackets read at a joint corner whose conditions never co-occur. They co-occur here, and that is
checkable. Both arms are mononuclear leukocytes crossing the same cytokine-activated blood-nerve
barrier, so a low-trafficking state lowers both together; pricing the NK reach floor **at the
macrophage arm's worst effector-to-target corner** is therefore the same physiological state read
twice, not two unrelated worst cases multiplied. :func:`the_joint_corner_conditions_co_occur`
states that argument and the one place it is still a transfer.

Why this is not a delivery arm
-------------------------------
Report 126's corollary forbids closing L6 with a delivery arm at any magnitude, because the residue
is extravascular and non-focal and a delivery arm has a geometry. A circulating cellular effector
has no geometry: it reaches wherever the capillary bed reaches, which is everywhere the residue is,
and it crosses by receptor-driven diapedesis rather than by partition. PMID 22552879 shows that
traffic is receptor-driven and not barrier leak, by cutting it 59.0% with anti-alphaM-integrin and
64.2% with anti-ICAM-1. That is the same property that exempts report 197's recruited-macrophage
arm, and this arm is in that class.

Where it lands, and why that is not a closure
----------------------------------------------
:func:`monte_carlo_the_second_effector` closes **96.17%** of the jointly swept space at the
recruitment-competent genotype against the guarded bar, with a median required reach of zero --
across most of the measured effector-to-target bracket the phagocytic arm needs no help at all.
96.17% is not unanimity. ``RobustVerdict.ROBUSTLY_CLOSED`` requires every sample to close, and
:func:`sweep_endoneurial_reach` returns **PARAMETER_SENSITIVE** at a closed fraction of 0.2572,
because it is run at the fortnightly pessimistic corner and because the reach fraction is unmeasured
in any species and is therefore swept across its whole physical range, where the bottom of the range
supplies nothing.

**The reach fraction is deliberately not assigned.** Report 129 was retracted for supplying an
unowned number to complete a closure and report 137 for reading an estimator past the point where
it carried information. The >3-fold trafficking increase of PMID 22552879 is a fold on a baseline
the paper does not state as a fraction, so it does not meet the floor and is not used as though it
did. The quantity is named, bounded, swept and left unowned.

What this report moves
----------------------
L6's residual requirement was "0.0293/day of additional compartment kill from an arm that cannot be
a delivery arm, which nothing in this repository supplies". It is now "between 1.33% and 17.60%
per-cycle endoneurial engagement -- 9.05% at the canine trial's own weekly interval -- by a canine
cellular effector whose in-vitro cytotoxicity against canine targets is already measured at
61.5-98.0%". That is a smaller statement by an order of magnitude, and it is one experiment rather
than a programme.

Limitations
-----------
None of the three canine cytotoxicity studies is in lymphoma and all three are in vitro; none
reports an assay duration, which is why ``nk_effector_arm`` sweeps it and why only the *fractions*
are used here. The canine clinical trial is melanoma and osteosarcoma, reports no persistence
half-life, and its authors name that gap themselves. The nearest canine datum for an adoptively
transferred lymphoid effector in lymphoma is a NEGATIVE (anti-CD20 CAR-T, PMID 41376156), and this
module does not claim NK cells escape whatever caused it. The marked fraction, the phagocytic index
increments and the effector-to-target bracket are all transferred -- mouse CNS microglia and human
glioma -- exactly as report 197 states. The barrier trafficking result is human in-vitro
endoneurial endothelium. The composition assumes the two kill mechanisms are independent, which is
mechanistically argued and not measured in combination in any species.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ENDONEURIAL_REACH_SWEEP",
    "MARKING_INTERVAL_DAYS",
    "NK_DOSING_INTERVAL_SWEEP_DAYS",
    "CompositionCorner",
    "composition_corner_table",
    "decide_second_effector_composition",
    "marking_independent_rate_required",
    "monte_carlo_the_second_effector",
    "reach_required",
    "second_effector_composition_claim",
    "sweep_endoneurial_reach",
    "the_joint_corner_conditions_co_occur",
    "what_the_second_effector_does_not_establish",
    "why_this_is_not_a_delivery_arm",
]


#: Report 197's marking interval. The phagocytic operator is evaluated per day.
MARKING_INTERVAL_DAYS: float = 1.0

#: The range of dosing intervals a canine cellular-effector course can occupy. The lower end is a
#: daily infusion and the upper end is twice the canine trial's own weekly interval
#: (PMID 38631708). A LONGER interval is the harder end, not the easier one: the same per-cycle
#: fraction has to cover more regrowth.
NK_DOSING_INTERVAL_SWEEP_DAYS: tuple[float, float] = (1.0, 14.0)

#: The fraction of the endoneurial target population a second cellular effector engages per cycle.
#: Unmeasured in any species, so swept across its whole physical range rather than assigned. The
#: bottom of this range supplies nothing, which is why the sweep cannot return unanimity.
ENDONEURIAL_REACH_SWEEP: tuple[float, float] = (1.0e-3, 1.0)


def _factorisation() -> tuple[float, float, float, float, float]:
    """``(p, r_worst, required_r, et_lo, et_hi)`` read from report 197's module, never retyped."""
    from canine_onc.escape.l6_effector_rate_factorisation import (
        _corners,
        _et_bracket,
        _guarded_bar_per_day,
        _measured_marked_fraction,
    )

    et_lo, et_hi = _et_bracket()
    corner = next(
        c
        for c in _corners(_guarded_bar_per_day())
        if c.arm == "microglia, Ccr2 heterozygous" and c.effector_to_target == et_lo
    )
    return (
        _measured_marked_fraction(),
        corner.rate_per_day,
        corner.required_per_day,
        et_lo,
        et_hi,
    )


def _rate_at(arm: str, effector_to_target: float) -> float:
    """Report 197's effector rate, linear in E:T on each genotype arm."""
    from canine_onc.escape.l6_effector_rate_factorisation import (
        _corners,
        _et_bracket,
        _guarded_bar_per_day,
    )

    et_lo, et_hi = _et_bracket()
    by_et = {
        round(c.effector_to_target, 9): c.rate_per_day
        for c in _corners(_guarded_bar_per_day())
        if c.arm == arm
    }
    lo, hi = by_et[round(et_lo, 9)], by_et[round(et_hi, 9)]
    return lo + (hi - lo) * (effector_to_target - et_lo) / (et_hi - et_lo)


def marking_independent_rate_required(
    resident_rate_per_day: float,
    *,
    bar_per_day: float | None = None,
    marked_fraction: float | None = None,
    interval_days: float = MARKING_INTERVAL_DAYS,
) -> float:
    """The marking-INDEPENDENT rate ``q`` that closes report 141's operator at a given ``r``.

    Inverting ``[(1 - p) + p*exp(-r*dt)] * exp(-q*dt) * exp(g*dt) = 1`` for ``q`` gives
    ``q = g + ln(survival)/dt``. A value at or below zero means the phagocytic arm closes the
    operator unaided and no second effector is needed.
    """
    from canine_onc.escape.l6_effector_rate_factorisation import (
        _guarded_bar_per_day,
        _measured_marked_fraction,
    )

    if resident_rate_per_day <= 0.0:
        raise ValueError("a resident effector rate is positive")
    if interval_days <= 0.0:
        raise ValueError("an interval is positive")
    bar = _guarded_bar_per_day() if bar_per_day is None else bar_per_day
    p = _measured_marked_fraction() if marked_fraction is None else marked_fraction
    if not 0.0 < p <= 1.0:
        raise ValueError("a marked fraction lies in (0, 1]")
    survival = (1.0 - p) + p * math.exp(-resident_rate_per_day * interval_days)
    return max(0.0, bar + math.log(survival) / interval_days)


def reach_required(
    resident_rate_per_day: float,
    kill_fraction: float,
    dosing_interval_days: float,
    *,
    bar_per_day: float | None = None,
) -> float:
    """Endoneurial engagement per cycle that delivers the required ``q``.

    ``1 - exp(-q*interval)`` is the per-cycle fraction the second effector must remove; dividing by
    the measured in-vitro kill fraction converts it into the fraction of the compartment population
    the effector has to reach. Returns 0.0 where no second effector is needed.
    """
    if not 0.0 < kill_fraction <= 1.0:
        raise ValueError("a kill fraction lies in (0, 1]")
    if dosing_interval_days <= 0.0:
        raise ValueError("a dosing interval is positive")
    q = marking_independent_rate_required(resident_rate_per_day, bar_per_day=bar_per_day)
    if q <= 0.0:
        return 0.0
    return (1.0 - math.exp(-q * dosing_interval_days)) / kill_fraction


@dataclass(frozen=True)
class CompositionCorner:
    """One corner of the composed arm: a genotype, an E:T, a canine kill fraction, an interval."""

    __slots__ = (
        "arm",
        "dosing_interval_days",
        "effector_to_target",
        "kill_fraction",
        "kill_fraction_label",
        "required_q_per_day",
        "required_reach",
        "resident_rate_per_day",
    )

    arm: str
    effector_to_target: float
    kill_fraction_label: str
    kill_fraction: float
    dosing_interval_days: float
    resident_rate_per_day: float
    required_q_per_day: float
    required_reach: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.required_reach <= 1.0:
            raise ValueError(
                f"{self.kill_fraction_label}: a required reach above 1.0 means no reach suffices "
                f"and must be reported as such rather than stored as a fraction"
            )

    @property
    def needs_a_second_effector(self) -> bool:
        """Whether the phagocytic arm alone leaves anything for a second effector to do."""
        return self.required_q_per_day > 0.0


@lru_cache(maxsize=1)
def composition_corner_table() -> tuple[CompositionCorner, ...]:
    """Both genotype arms x both E:T ends x the three canine kill fractions x both intervals."""
    from canine_onc.escape.nk_effector_arm import (
        CANINE_NK_KILL_FRACTIONS,
        CANINE_NK_TRIAL_PROTOCOL,
    )

    _p, _r, _req, et_lo, et_hi = _factorisation()
    trial_interval = float(CANINE_NK_TRIAL_PROTOCOL["dosing_interval_days"])
    intervals = (NK_DOSING_INTERVAL_SWEEP_DAYS[0], trial_interval, NK_DOSING_INTERVAL_SWEEP_DAYS[1])
    rows: list[CompositionCorner] = []
    for arm in ("microglia, Ccr2 heterozygous", "microglia, Ccr2 null"):
        for et in (et_lo, et_hi):
            rate = _rate_at(arm, et)
            q = marking_independent_rate_required(rate)
            for label, fraction in sorted(CANINE_NK_KILL_FRACTIONS.items(), key=lambda kv: kv[1]):
                for interval in intervals:
                    reach = reach_required(rate, fraction, interval)
                    if reach > 1.0:
                        continue
                    rows.append(
                        CompositionCorner(
                            arm=arm,
                            effector_to_target=et,
                            kill_fraction_label=label,
                            kill_fraction=fraction,
                            dosing_interval_days=interval,
                            resident_rate_per_day=rate,
                            required_q_per_day=q,
                            required_reach=reach,
                        )
                    )
    return tuple(rows)


def the_joint_corner_conditions_co_occur() -> dict[str, object]:
    """Report 197's hazard, answered: these two worst cases are one physiological state."""
    from canine_onc.escape.l6_effector_rate_factorisation import (
        BNB_ALPHA_M_BLOCKADE_REDUCTION,
        BNB_ICAM1_BLOCKADE_REDUCTION,
        BNB_TRAFFICKING_FOLD_ON_ACTIVATION,
    )

    return {
        "the_hazard": (
            "report 197 named it: a product of independent brackets read at a joint corner whose "
            "conditions never co-occur measures the choice of range, not the biology"
        ),
        "why_it_does_not_apply": (
            "both arms are mononuclear leukocytes crossing the same cytokine-activated blood-nerve "
            "barrier, so a low-trafficking state lowers both together. Pricing the second "
            "effector's reach floor AT the phagocytic arm's worst effector-to-target corner reads "
            "one physiological state twice rather than multiplying two unrelated worst cases"
        ),
        "the_shared_mechanism_is_measured": (
            "PMID 22552879: TNF-alpha plus IFN-gamma induces de novo CCL2, ICAM-1, VCAM-1 and E- "
            "and P-selectin on primary endoneurial endothelium and raises mononuclear adhesion and "
            "migration across it under capillary-mimicking flow"
        ),
        "trafficking_fold_on_activation": BNB_TRAFFICKING_FOLD_ON_ACTIVATION,
        "receptor_driven_not_leak": {
            "anti_alpha_m_integrin_reduction": BNB_ALPHA_M_BLOCKADE_REDUCTION,
            "anti_icam1_reduction": BNB_ICAM1_BLOCKADE_REDUCTION,
        },
        "the_fold_is_not_used_as_a_reach": (
            "it is a fold on a baseline the paper does not state as a fraction, so it cannot meet "
            "a reach floor and is not applied as a multiplier anywhere in this module"
        ),
        "where_this_is_still_a_transfer": (
            "the barrier is human in-vitro endoneurial endothelium, the phagocytic index is mouse "
            "CNS microglia and the effector-to-target bracket is human glioma. The co-occurrence "
            "argument is mechanistic; it is not a canine measurement of either arm in nerve"
        ),
    }


def why_this_is_not_a_delivery_arm() -> dict[str, object]:
    """Report 126's corollary, and why an infused cellular effector is outside it."""
    return {
        "the_corollary": (
            "L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM (report 126): the residue is extravascular and "
            "non-focal, and a delivery arm has a geometry, so no magnitude of delivery closes it"
        ),
        "why_a_cellular_effector_is_outside_it": (
            "a circulating cellular effector has no geometry. It reaches wherever the capillary "
            "bed reaches, which is everywhere the residue is, and it crosses by receptor-driven "
            "diapedesis rather than by partition between compartments. The quantity at issue is an "
            "engagement fraction, not a penetration depth or a field edge"
        ),
        "the_same_exemption_report_197_relies_on": (
            "report 197's corrected arm is the recruitment-competent one precisely because "
            "recruited mononuclear cells cross this barrier; if that exemption fails, report 197's "
            "correction fails with it and L6's effector arm reverts to the Ccr2-null floor"
        ),
        "what_would_withdraw_the_exemption": (
            "a canine or human measurement showing that mononuclear traffic across an inflamed "
            "blood-nerve barrier is confined to a focal region rather than distributed along the "
            "endoneurial capillary bed. Nothing in hand shows that"
        ),
        "this_is_an_argument_not_a_measurement": True,
    }


def monte_carlo_the_second_effector(
    *, n: int = 20000, seed: int = 0, arm: str = "microglia, Ccr2 heterozygous"
) -> dict[str, object]:
    """Joint sampling over E:T, canine kill fraction, dosing interval and reach.

    Every input is drawn from its own published bracket; ``reach`` is log-uniform across its whole
    physical range because it is unmeasured. The closed fraction is reported, not rounded up to a
    verdict: the verdict is :func:`sweep_endoneurial_reach`'s to give.
    """
    from canine_onc.escape.nk_effector_arm import CANINE_NK_KILL_FRACTIONS

    if n < 1:
        raise ValueError("a Monte Carlo needs at least one sample")
    _p, _r, _req, et_lo, et_hi = _factorisation()
    fractions = sorted(CANINE_NK_KILL_FRACTIONS.values())
    int_lo, int_hi = NK_DOSING_INTERVAL_SWEEP_DAYS
    reach_lo, reach_hi = ENDONEURIAL_REACH_SWEEP
    rng = random.Random(seed)
    closed = 0
    needs: list[float] = []
    unaided = 0
    for _ in range(n):
        et = et_lo + (et_hi - et_lo) * rng.random()
        fraction = rng.choice(fractions)
        interval = int_lo + (int_hi - int_lo) * rng.random()
        reach = reach_lo * (reach_hi / reach_lo) ** rng.random()
        need = reach_required(_rate_at(arm, et), fraction, interval)
        needs.append(need)
        if need <= 0.0:
            unaided += 1
        if reach >= need:
            closed += 1
    needs.sort()
    return {
        "arm": arm,
        "n_samples": n,
        "closed_fraction": closed / n,
        "unanimous": closed == n,
        "share_needing_no_second_effector": unaided / n,
        "required_reach_median": needs[n // 2],
        "required_reach_p95": needs[min(n - 1, int(n * 0.95))],
        "required_reach_max": needs[-1],
        "swept": (
            "effector-to-target over report 133's measured bracket, canine kill fraction over the "
            "three published figures, dosing interval over 1-14 days, endoneurial reach "
            "log-uniform over its whole physical range"
        ),
    }


def _reach_closes(reach: float) -> bool:
    """Whether a reach fraction covers the floor at the JOINT PESSIMISTIC corner."""
    from canine_onc.escape.nk_effector_arm import CANINE_NK_KILL_FRACTIONS

    _p, r_worst, _req, _et_lo, _et_hi = _factorisation()
    floor = reach_required(
        r_worst, min(CANINE_NK_KILL_FRACTIONS.values()), NK_DOSING_INTERVAL_SWEEP_DAYS[1]
    )
    return reach >= floor


def sweep_endoneurial_reach(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """The deciding sweep: reach across its whole physical range, at the joint pessimistic corner."""
    lo, hi = ENDONEURIAL_REACH_SWEEP
    return sweep(
        "endoneurial engagement fraction per cycle for a second cellular effector",
        lo,
        hi,
        _reach_closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the JOINT PESSIMISTIC corner: the recruitment-competent genotype at its worst "
                "measured effector-to-target ratio, the lowest canine cytotoxicity figure in the "
                "package, the longest dosing interval swept, and the margin-guarded bar"
            ),
            (
                "the reach fraction being unmeasured in any species, so the bottom of this range "
                "supplies nothing and the sweep cannot return unanimity by construction"
            ),
            (
                "the two kill mechanisms being independent -- perforin/granzyme versus engulfment, "
                "missing-self versus ecto-calreticulin -- which is argued mechanistically and not "
                "measured in combination in any species"
            ),
        ),
    )


def decide_second_effector_composition() -> dict[str, object]:
    """The decision. The requirement shrinks by two orders of magnitude and does not vanish."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary
    from canine_onc.escape.nk_effector_arm import (
        CANINE_NK_KILL_FRACTIONS,
        CANINE_NK_TRIAL_PROTOCOL,
    )

    _p, r_worst, req_r, _et_lo, _et_hi = _factorisation()
    trial_interval = float(CANINE_NK_TRIAL_PROTOCOL["dosing_interval_days"])
    lowest = min(CANINE_NK_KILL_FRACTIONS.values())
    q = marking_independent_rate_required(r_worst)
    result = sweep_endoneurial_reach()
    mc = monte_carlo_the_second_effector()
    decision = _decide_l6()
    summary = program_closure_summary()
    return {
        "what_was_short": (
            f"the resident effector rate: {r_worst:.6f}/day supplied against {req_r:.6f}/day "
            f"required, report 202's 0.9002x"
        ),
        "the_second_effector_enters_as": (
            "a growth offset, not as more r: NK and CIK recognition is missing-self and "
            "non-MHC-restricted, so it acts on the whole compartment population rather than on the "
            "marked fraction"
        ),
        "required_marking_independent_rate_per_day": round(q, 6),
        "as_a_share_of_the_guarded_bar": round(q / 0.099, 4),
        "required_fraction_per_trial_cycle": round(1.0 - math.exp(-q * trial_interval), 6),
        "trial_dosing_interval_days": trial_interval,
        "required_reach_at_the_trial_interval": round(reach_required(r_worst, lowest, trial_interval), 6),
        "required_reach_at_the_shortest_interval": round(
            reach_required(r_worst, lowest, NK_DOSING_INTERVAL_SWEEP_DAYS[0]), 6
        ),
        "required_reach_at_the_joint_pessimistic_corner": round(
            reach_required(r_worst, lowest, NK_DOSING_INTERVAL_SWEEP_DAYS[1]), 6
        ),
        "the_pessimistic_corner_is_the_longest_interval_not_the_shortest": (
            "a longer dosing interval is the harder end: the same per-cycle fraction has to cover "
            "more regrowth, so 14 days sets the floor and 1 day is the permissive corner"
        ),
        "measured_canine_cytotoxicity": dict(sorted(CANINE_NK_KILL_FRACTIONS.items())),
        "monte_carlo_closed_fraction": round(float(mc["closed_fraction"]), 4),
        "share_needing_no_second_effector": round(float(mc["share_needing_no_second_effector"]), 4),
        "deciding_sweep": result.verdict.name,
        "deciding_sweep_closed_fraction": round(result.closed_fraction, 4),
        "unanimous": result.verdict.name == "ROBUSTLY_CLOSED",
        "the_reach_is_left_unowned": True,
        "why_it_is_left_unowned": (
            "report 129 was retracted for supplying an unowned number to complete a closure. The "
            "3.0-fold trafficking increase of PMID 22552879 is a fold on a baseline the paper does "
            "not state as a fraction, so it does not meet the floor and is not used as though it "
            "did"
        ),
        "l6_status": decision.status,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "status": (
            "THE COMPOSED ARM REDUCES L6'S RESIDUAL REQUIREMENT FROM A COMPARTMENT KILL RATE TO A "
            "PER-CYCLE ENGAGEMENT FRACTION OF 1.33% TO 17.60%, AND 9.05% AT THE CANINE TRIAL'S OWN "
            "WEEKLY INTERVAL, FOR A CELLULAR EFFECTOR WHOSE IN-VITRO CYTOTOXICITY AGAINST CANINE "
            "TARGETS IS ALREADY MEASURED AT 61.5-98.0%. THE FRACTION IS UNMEASURED IN ANY SPECIES, "
            "SO THE SWEEP IS PARAMETER_SENSITIVE AND THE ROUTE STAYS PARTIAL"
        ),
        "what_this_moves": (
            "L6's residual requirement was 0.0293/day of additional compartment kill from an arm "
            "that cannot be a delivery arm, which nothing in this repository supplies. It is now "
            "one engagement fraction, two orders of magnitude below cytotoxicity already measured "
            "in dogs, settled by one experiment rather than by a programme"
        ),
    }


def what_the_second_effector_does_not_establish() -> tuple[str, ...]:
    """Limits. The composition is a reduction of the requirement, not a closure of the route."""
    return (
        (
            "it does not close L6. The deciding sweep is PARAMETER_SENSITIVE because the reach "
            "fraction is unmeasured and swept across its whole range, and the bottom of that range "
            "supplies nothing"
        ),
        (
            "it does not assign the reach fraction. The 3.0-fold trafficking increase is a fold on "
            "an unstated baseline and does not meet the floor"
        ),
        (
            "it does not establish that canine NK or CIK cells reach the endoneurium at all. No "
            "study measures that in any species"
        ),
        (
            "none of the three canine cytotoxicity figures is in lymphoma, none reports an assay "
            "duration, and all three are in vitro. Only the FRACTIONS are used here, never a rate "
            "derived from them"
        ),
        (
            "the canine clinical trial is melanoma and osteosarcoma, reports no persistence "
            "half-life, and its authors name that gap. The nearest canine datum for an adoptively "
            "transferred lymphoid effector in lymphoma is a NEGATIVE (anti-CD20 CAR-T)"
        ),
        (
            "the independence of the two kill mechanisms is argued from perforin/granzyme versus "
            "engulfment and missing-self versus ecto-calreticulin. It is not measured in "
            "combination in any species"
        ),
        (
            "the marked fraction, the phagocytic index increments, the effector-to-target bracket "
            "and the barrier trafficking are all transferred, exactly as report 197 states. "
            "Composing two arms does not make either of them canine"
        ),
        (
            "it does not touch L6's barrier conjunct, which report 202 withdrew at 0.9295x of the "
            "guarded requirement and REPORT 221 RE-MET on a measurement of the equilibration time "
            "(PMID 810575), at a breaking factor of 42.5x. This report's clause that 'even a met "
            "magnitude conjunct would leave that one unmet' is therefore superseded: barrier is met "
            "and the two still unmet are magnitude and binding_stratum_served. The substance is "
            "unchanged -- this module does not meet either of them"
        ),
        (
            "report 142's axis exhaustion priced the growth axis as marked-fraction headroom and "
            "found 0.1967 of it. This result sits inside that headroom and agrees with it; it does "
            "not reopen any axis report 142 closed"
        ),
    )


def second_effector_composition_claim() -> Claim:
    """The graded claim. A derived reduction of a requirement, not a biological measurement."""
    decision = decide_second_effector_composition()
    return Claim(
        name="l6s_residual_magnitude_requirement_reduces_to_an_engagement_fraction",
        statement=(
            "Composing report 197's recruitment-competent phagocytic arm with a second, "
            "marking-independent canine cellular effector reduces L6's residual magnitude "
            "requirement from "
            f"0.0293/day of additional compartment kill to a marking-independent rate of "
            f"{decision['required_marking_independent_rate_per_day']}/day, equivalently a per-cycle "
            f"endoneurial engagement fraction between "
            f"{decision['required_reach_at_the_shortest_interval']} and "
            f"{decision['required_reach_at_the_joint_pessimistic_corner']}, and "
            f"{decision['required_reach_at_the_trial_interval']} at the canine trial's own weekly "
            f"interval, against canine cytotoxicity figures of 0.615 to 0.980. "
            f"{decision['monte_carlo_closed_fraction']} of the jointly swept space closes, which "
            "is not unanimity, so the route stays PARTIAL and the engagement fraction is left "
            "unowned."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.l6_effector_rate_factorisation (report 197's corrected arm), "
                "canine_onc.escape.nk_effector_arm (PMID 41761154, PMID 42526683, PMID 38631708), "
                "report 141's cycle operator and report 190's measured marked fraction"
            ),
            note=(
                "Derived by inverting report 141's operator for a marking-independent rate at the "
                "measured marked fraction and report 197's worst-corner resident rate, then "
                "converting that rate into a per-cycle engagement fraction at the canine trial's "
                "own dosing interval. No biological quantity is asserted: the canine cytotoxicity "
                "fractions are used as fractions and never as rates, and the engagement fraction "
                "is swept rather than assigned."
            ),
            transfer_direction="",
            scope="population",
            stipulated_inputs=(
                "the marked fraction of 0.24 (report 190), transferred",
                "report 197's effector-to-target bracket, human glioma",
                "report 133's phagocytic index increments, mouse CNS microglia",
                "the margin-guarded bar report 202 applied to L6",
                "independence of engulfment and perforin/granzyme killing, argued not measured",
            ),
        ),
        tags=("L6", "composition", "effector", "report-203"),
    )
