"""Why in-vitro-derived kill rates must be discounted, and by how much.

The contradiction this resolves
-------------------------------
The priced lymphoma catalogue has carried an unresolved conflict since it was ported:
verdinexor's derived kill of 0.27/day clears the 0.090/day growth bar three times over, yet
its own phase-II durability is an ORR of 37% -- which is not what a threefold supra-bar kill
looks like. The catalogue records that as a caveat ("DISAGREES with measured clinical
durability") and leaves it there. A caveat is not an explanation, and leaving it unexplained
let every downstream route inherit an inflated number.

This module explains it, from measured canine inputs only, and turns the explanation into a
discount factor every arm is re-priced through.

The calibration
---------------
CHOP's four arms have in-vitro-derived kills summing to ``k_add`` under Bliss/HSA
independence (the repo's own synergy convention: independent mechanisms on one compartment
add). If that sum were delivered in vivo, CHOP would drive the burden down at
``k_add - g`` per day. It does not: CHOP's measured median progression-free survival is
~176 days, and progression means the burden has returned to its presenting level.

Write ``eta`` for the fraction of the in-vitro additive kill actually delivered. Over an
induction of ``T_ind`` days the program achieves

    depth (logs) = (k_add * eta - g) * T_ind / ln(10)

and then regrowth at the bar carries the burden back to baseline in

    t_regrow = depth * ln(10) / g

Progression is observed at ``PFS = T_ind + t_regrow``. Substituting and solving, the
induction-duration terms cancel almost entirely and leave a one-line result:

    **eta = g * PFS / (k_add * T_ind)**

Two consequences fall straight out, and neither needed a new measurement.

**1. The delivery discount is large.** For CHOP's canonical 19-week induction
(``T_ind`` = 133 d), ``eta`` = 0.090 x 176 / (0.52 x 133) = **0.23**. In-vitro-derived
rates overstate delivered kill by roughly fourfold, which is precisely the size of the
verdinexor discrepancy the catalogue could not explain: 0.27/day delivered at eta = 0.23 is
0.062/day, comfortably sub-bar, and a sub-bar agent producing a 37% response rate is no
longer a contradiction.

**2. The induction duration is bounded from below by arithmetic.** ``eta <= 1`` is forced
(an agent cannot deliver more than its in-vitro ceiling), so

    T_ind >= g * PFS / k_add

which for CHOP is 30.5 days. Any claim that CHOP achieves its 176-day PFS from a shorter
induction requires a delivered kill above the in-vitro sum, and is refused.

What it is and is not
---------------------
``eta`` is a LUMPED factor. It absorbs protein binding, tumour penetration, schedule gaps,
the difference between a 72-hour culture IC50 and a dosing interval, and any sub-additivity
between arms. It does not identify which of those dominates, and this module does not
pretend to: it is a calibration, not a mechanism. Its value is that every number downstream
is now on the same footing as CHOP's measured durability instead of floating free of it.

Honest consequences, stated before they are applied
----------------------------------------------------
Re-pricing through ``eta`` moves verdicts in BOTH directions. It explains the catalogue's
standing contradiction, and it also pushes the designed program of report 036 further from
its binding threshold rather than closer. That is the output; the module was built to settle
the question, not to reach a verdict.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.lymphoma_closure_program import (
    LYMPHOMA_BAR_PER_DAY,
    dominant_unknown,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "CHOP_ADDITIVE_KILL_PER_DAY",
    "CHOP_ARM_KILLS_PER_DAY",
    "CHOP_PFS_DAYS",
    "COMPLETE_REMISSION_LOGS",
    "DESIGNED_ADDITIVE_KILL_PER_DAY",
    "INDUCTION_SWEEP_DAYS",
    "DeliveryCalibration",
    "calibrate",
    "delivery_efficiency",
    "eta_bracket",
    "induction_bracket",
    "max_induction_days",
    "min_induction_days",
    "recalibrated_backbone_ledger",
    "sweep_delivery_efficiency",
    "sweep_route_threshold",
]

CHOP_PFS_DAYS = 176.0
"""Measured median progression-free survival under CHOP in canine multicentric lymphoma."""

CHOP_ARM_KILLS_PER_DAY: dict[str, float] = {
    "doxorubicin": 0.15,
    "vincristine": 0.15,
    "cyclophosphamide": 0.12,
    "prednisolone": 0.10,
}
"""In-vitro-derived per-arm kills, as the priced catalogue carries them.

Every one is flagged REGIMEN-CALIBRATED or BRACKET in ``regimen_margin`` -- i.e. the
catalogue already says they are not strict measurements. Cyclophosphamide's active-metabolite
IC50 differs 87x between laboratories and prednisolone's two canine measurements disagree
~15x. Summing them is therefore a deliberately GENEROUS upper bound on what CHOP could
deliver, which is the right direction for a discount factor: it makes ``eta`` as large as the
inputs permit, so the discount it implies is the mildest defensible one.
"""

CHOP_ADDITIVE_KILL_PER_DAY = sum(CHOP_ARM_KILLS_PER_DAY.values())
"""Bliss/HSA-independent sum: independent mechanisms on one compartment add."""

INDUCTION_SWEEP_DAYS: tuple[float, float] = (31.0, 176.0)
"""Induction duration, swept from the arithmetic floor to the whole PFS window.

The lower end is not a guess: ``eta <= 1`` forces ``T_ind >= g*PFS/k_add`` = 30.5 d, so 31 d
is the shortest induction consistent with CHOP's own measured PFS. The upper end is the
degenerate case where induction never ends.
"""


COMPLETE_REMISSION_LOGS: tuple[float, float] = (2.0, 4.0)
"""Logs of depth a clinical complete remission requires, swept.

Not a free parameter: CHOP produces complete remission in most treated dogs, and a CR means
the disease is no longer clinically detectable. A reduction of 1.7 logs -- which is what the
calibration returns at a 133-day induction -- does not produce that. So the CR rate is itself
a CONSTRAINT on the calibration, and it bites from the opposite side to ``eta <= 1``.
"""


def max_induction_days(
    cr_logs: float = 3.0,
    pfs_days: float = CHOP_PFS_DAYS,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> float:
    """The LONGEST induction consistent with achieving ``cr_logs`` of depth.

    Substituting ``eta = g*PFS/(k_add*T)`` into the depth expression makes ``k_add`` and
    ``eta`` cancel outright, leaving

        depth = (g*PFS - g*T) / ln(10)

    so depth depends only on the bar, the PFS and the induction duration -- not on any
    agent's potency at all. Requiring ``depth >= cr_logs`` gives

        T <= PFS - cr_logs * ln(10) / g

    This is the second bound, and it is the more interesting one: it says the observed
    combination of a 176-day PFS and a deep remission is only self-consistent if the kill is
    delivered EARLY. CHOP front-loads its cytotoxic dose, so that is the expected answer, and
    the calibration reproducing it without being told is a check on the method.
    """
    return pfs_days - cr_logs * math.log(10.0) / bar_per_day


def induction_bracket(cr_logs: float = 3.0) -> tuple[float, float]:
    """Bracket the induction between the two independent constraints, and hence bracket eta.

    Lower bound from ``eta <= 1`` (an agent cannot out-deliver its in-vitro ceiling); upper
    bound from the depth a complete remission requires. Raises if they cross, which would
    mean no induction duration explains the observed data and the input set is inconsistent.
    """
    lo = min_induction_days()
    hi = max_induction_days(cr_logs)
    if hi <= lo:
        raise ValueError(
            f"no induction duration is consistent with both eta <= 1 (T >= {lo:.1f} d) and "
            f"{cr_logs:.1f} logs of remission depth (T <= {hi:.1f} d): the inputs cannot all "
            f"be true together"
        )
    return lo, hi


def eta_bracket(cr_logs: float = 3.0) -> tuple[float, float]:
    """The admissible range of delivery efficiency, from the induction bracket."""
    lo_t, hi_t = induction_bracket(cr_logs)
    return delivery_efficiency(hi_t), delivery_efficiency(lo_t)


def min_induction_days(
    pfs_days: float = CHOP_PFS_DAYS,
    additive_kill_per_day: float = CHOP_ADDITIVE_KILL_PER_DAY,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> float:
    """The shortest induction consistent with the observed PFS, forced by ``eta <= 1``."""
    if additive_kill_per_day <= 0:
        raise ValueError("additive kill must be positive")
    return bar_per_day * pfs_days / additive_kill_per_day


def delivery_efficiency(
    induction_days: float,
    pfs_days: float = CHOP_PFS_DAYS,
    additive_kill_per_day: float = CHOP_ADDITIVE_KILL_PER_DAY,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> float:
    """``eta = g * PFS / (k_add * T_ind)``: the delivered fraction of in-vitro additive kill.

    Raises if the inputs would require ``eta > 1``, which would mean delivering more kill
    than the in-vitro ceiling allows. That is a refusal, not a clamp: silently capping it
    would hide an inconsistent input set.
    """
    if induction_days <= 0:
        raise ValueError("induction duration must be positive")
    eta = bar_per_day * pfs_days / (additive_kill_per_day * induction_days)
    if eta > 1.0:
        raise ValueError(
            f"eta = {eta:.3f} > 1: an induction of {induction_days:.1f} d cannot reach a "
            f"{pfs_days:.0f} d PFS without exceeding the in-vitro additive ceiling of "
            f"{additive_kill_per_day:.3f}/day. Minimum induction is "
            f"{min_induction_days(pfs_days, additive_kill_per_day, bar_per_day):.1f} d"
        )
    return eta


def logs_of_depth(
    induction_days: float,
    eta: float,
    additive_kill_per_day: float = CHOP_ADDITIVE_KILL_PER_DAY,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> float:
    """Depth in logs achieved during induction at delivered kill ``k_add * eta``."""
    net = additive_kill_per_day * eta - bar_per_day
    return max(0.0, net * induction_days / math.log(10.0))


@dataclass(frozen=True)
class DeliveryCalibration:
    """What CHOP's measured durability implies about in-vitro-derived kill rates."""

    induction_days: float
    pfs_days: float
    additive_kill_per_day: float
    bar_per_day: float
    eta: float
    depth_logs: float

    @property
    def overstatement_fold(self) -> float:
        """How many times the in-vitro additive sum overstates delivered kill."""
        return 1.0 / self.eta

    @property
    def delivered_kill_per_day(self) -> float:
        return self.additive_kill_per_day * self.eta

    def discount(self, in_vitro_kill_per_day: float) -> float:
        """Re-price any in-vitro-derived rate onto CHOP's measured footing."""
        return in_vitro_kill_per_day * self.eta


def calibrate(induction_days: float = 133.0) -> DeliveryCalibration:
    """Calibrate at a given induction duration; 133 d is a 19-week CHOP protocol."""
    eta = delivery_efficiency(induction_days)
    return DeliveryCalibration(
        induction_days=induction_days,
        pfs_days=CHOP_PFS_DAYS,
        additive_kill_per_day=CHOP_ADDITIVE_KILL_PER_DAY,
        bar_per_day=LYMPHOMA_BAR_PER_DAY,
        eta=eta,
        depth_logs=logs_of_depth(induction_days, eta),
    )


def sweep_delivery_efficiency(target_kill_per_day: float, *, n: int = 2000) -> RobustnessResult:
    """Does an in-vitro rate still clear the bar once discounted, across all admissible eta?"""
    lo, hi = INDUCTION_SWEEP_DAYS

    def closes(induction_days: float) -> bool:
        return calibrate(induction_days).discount(target_kill_per_day) > LYMPHOMA_BAR_PER_DAY

    return sweep(
        "CHOP induction duration (days), which fixes eta", lo, hi, closes, n=n,
        contingent_on=(
            "bliss-independent-additivity-of-CHOP-arms",
            "progression-means-return-to-presenting-burden",
        ),
    )


DESIGNED_ADDITIVE_KILL_PER_DAY = 0.27 + 0.15 + 0.12 + 0.10
"""Bliss-additive in-vitro sum for report 036's designed program.

verdinexor 0.27 (PMID 40872651 x 30143046) + a nitrosourea and rabacfosadine priced at the
catalogue's alkylator/nucleotide-analogue level (0.15, 0.12) + prednisolone 0.10. The two
middle figures are the weakest link: neither agent has its own canine potency measurement,
so they are carried at the level of the catalogue's comparable classes. That is stated here
rather than buried, because it is the one place this module borrows a number it did not
derive.
"""


def sweep_route_threshold(
    threshold_per_day: float,
    *,
    cr_logs: float = 3.0,
    additive_kill_per_day: float = DESIGNED_ADDITIVE_KILL_PER_DAY,
    n: int = 2000,
) -> RobustnessResult:
    """Does the designed program clear ``threshold_per_day`` across the whole eta bracket?"""
    lo_t, hi_t = induction_bracket(cr_logs)

    def closes(induction_days: float) -> bool:
        return delivery_efficiency(induction_days) * additive_kill_per_day > threshold_per_day

    return sweep(
        f"CHOP induction duration (days) fixing eta, vs {threshold_per_day:.3f}/day",
        lo_t, hi_t, closes, n=n,
        contingent_on=(
            "bliss-independent-additivity",
            "progression-means-return-to-presenting-burden",
            f"complete-remission-depth-{cr_logs:.0f}-logs",
        ),
    )


def recalibrated_backbone_ledger(cr_logs: float = 3.0) -> dict:
    """Re-decide report 036's dominant unknown with every rate on CHOP's measured footing."""
    cal = calibrate()
    lo_t, hi_t = induction_bracket(cr_logs)
    lo_e, hi_e = eta_bracket(cr_logs)
    thresholds = dominant_unknown()["thresholds_per_day"]
    k = DESIGNED_ADDITIVE_KILL_PER_DAY
    routes = {}
    for label, thr in thresholds.items():
        res = sweep_route_threshold(thr, cr_logs=cr_logs)
        routes[label] = {
            "threshold_per_day": thr,
            "delivered_range_per_day": (k * lo_e, k * hi_e),
            "sweep_verdict": res.verdict.name,
            "status": {
                "ROBUSTLY_CLOSED": "CLOSED",
                "ROBUSTLY_OPEN": "OPEN",
                "PARAMETER_SENSITIVE": "PARTIAL",
            }[res.verdict.name],
        }
    verdinexor_delivered = cal.discount(0.27)
    return {
        "cr_logs_assumed": cr_logs,
        "induction_bracket_days": (lo_t, hi_t),
        "eta_bracket": (lo_e, hi_e),
        "eta_at_19_week_induction": cal.eta,
        "overstatement_fold": cal.overstatement_fold,
        "designed_additive_in_vitro_per_day": k,
        "designed_delivered_range_per_day": (k * lo_e, k * hi_e),
        "routes": routes,
        "verdinexor": {
            "in_vitro_per_day": 0.27,
            "delivered_at_19_weeks_per_day": verdinexor_delivered,
            "clears_bar_at_19_weeks": verdinexor_delivered > LYMPHOMA_BAR_PER_DAY,
            "resolves": (
                "At a 19-week induction a delivered 0.062/day is SUB-BAR, which is what an "
                "ORR of 37% with non-durable responses actually looks like. The catalogue's "
                "standing contradiction was an artefact of pricing an in-vitro rate as though "
                "it were delivered, and it is now explained rather than annotated"
            ),
        },
        "claim": Claim(
            name="in-vivo delivery efficiency of in-vitro-derived canine lymphoma kill rates",
            statement=(
                f"Calibrating the Bliss-additive sum of CHOP's four in-vitro-derived arm kills "
                f"({CHOP_ADDITIVE_KILL_PER_DAY:.2f}/day) against CHOP's measured median PFS of "
                f"{CHOP_PFS_DAYS:.0f} d and the {LYMPHOMA_BAR_PER_DAY:.3f}/day growth bar gives "
                f"eta = g*PFS/(k_add*T_ind). Two independent constraints bracket it: eta <= 1 "
                f"forces T_ind >= {min_induction_days():.1f} d, and achieving {cr_logs:.0f} logs "
                f"of remission depth forces T_ind <= {hi_t:.1f} d, so eta lies in "
                f"[{lo_e:.3f}, {hi_e:.3f}] and in-vitro rates overstate delivered kill by "
                f"{1.0 / hi_e:.1f}-{1.0 / lo_e:.1f}-fold. Substituting eta into the depth "
                f"expression cancels k_add and eta entirely, leaving depth = g*(PFS - T)/ln(10) "
                f"-- a function of the bar, the PFS and the induction duration alone, with no "
                f"agent's potency in it."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source=(
                    "derivation:chop-pfs-inversion+branch:duplicate-codex-prefix-branch-lt1qh6"
                    "/LYMPHOMA_COVERAGE_LEDGER.md"
                ),
                note=(
                    "eta is LUMPED: it absorbs protein binding, penetration, schedule gaps, "
                    "the culture-IC50-to-dosing-interval mismatch and any sub-additivity, and "
                    "identifies none of them. The per-arm inputs are themselves "
                    "REGIMEN-CALIBRATED or BRACKET (cyclophosphamide 87x between labs, "
                    "prednisolone ~15x), so their sum is a generous upper bound and the "
                    "implied discount is the mildest defensible one."
                ),
            ),
        ),
    }
