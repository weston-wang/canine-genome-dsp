"""L7's efflux axis, settled by measurement -- and the corner five routes turn out to share.

Report 091 left L7 9.7% short: the resistant subclone must retain >= 0.3291 of backbone
sensitivity, against a mean **ASSUMED** at 0.30 (``ASSUMED_RETAINED_SENSITIVITY``). An assumption
sitting just below its own requirement is what held P(a dog closes) down to 0.007-0.25, and under
invariant 7 an assumed grade cannot close a route anyway. This module measures the quantity
instead, and then finds that measuring it does not close L7 -- for a reason that turns out to
matter more than L7.

Why the quantity became measurable
----------------------------------
Report 094 pinned the lethal-burden depth at 1.5048 logs. That converts **any** canine lymphoma
median survival into a derived course-averaged kill, ``k(T) = g - ln(10)*L/T``, with no free
parameter left. Before 094 every such inversion was a function of a swept scalar.

According to PubMed, Vajdovich et al. (*Acta Vet Hung* 2018, PMID 29958524) stratify 33 dogs with
multicentric lymphoma on CHOP +/- L-asparaginase by P-glycoprotein immunohistochemistry: median
overall survival **240 d** at Pgp positivity >= 35% versus **428 d** below it (relapse-free period
95 d vs 232 d; 18 of 33 dogs Pgp-positive). Inverting both arms at the pinned depth gives a
**measured** retained sensitivity for the resistant stratum.

All four derived kills land strictly inside ``(0, 0.090)``, which is a real self-consistency check:
a treated arm must show positive kill below the untreated bar, and nothing was tuned to make that
happen.

What the measurement does, and what it does not
-----------------------------------------------
It moves the central value from 0.30 (BELOW the 0.3291 requirement) to **0.9226** -- 2.80x the
requirement -- and the implied population mean to 0.9578. P(a dog FAILS) falls from **6.33e-01** to
**3.38e-10** at the same heterogeneity. That is twenty-two orders of magnitude at kappa = 50, on
canine data rather than an assumption.

**It still does not close L7**, and the reason is model FORM rather than biology. Retained
sensitivity is modelled as a Beta on ``(0, 1)``, which has positive mass below any threshold at
every finite concentration. So the failing region is non-empty for every kappa -- 3.38e-10 at 20,
3.54e-22 at 50, 1.62e-81 at 200, and underflowing to 0.0 in double precision at 1000 without ever
actually reaching zero. Invariant 7 says durability is a conjunction, never odds; a residual of
3.4e-10 per dog is odds. Promoting L7 on it is precisely the move the invariant forbids, so the
route stays PARTIAL and this module refuses the promotion rather than rounding the tail away.
Report 058 recorded the same lesson: unanimity over a finite sample is not emptiness of the
failing region.

The mechanistic floor, which does not need a distribution
---------------------------------------------------------
A Beta tail can be escaped by bounding the quantity mechanically instead of distributionally.
P-glycoprotein (ABCB1) effluxes hydrophobic small molecules of roughly 300-2000 Da. Three of the
program's arms are not pump cargo **on molecular grounds**, which is a stronger claim than a
literature lookup because it does not depend on an assay:

* caninized anti-CD20 mAb -- a ~150 kDa IgG acting extracellularly on CD20,
* tandem CD19/CD20 effector -- a protein/cell effector engaging from outside the membrane,
* oncolytic virus -- receptor-mediated entry and replication, not an effluxable solute.

Those three alone deliver **0.2655/day, 2.950x the bar**, and all three are MOMP-independent, so
the figure holds at the MOMP-deficient corner as well. **Efflux-mediated resistance therefore does
not defeat this program**, which is consistent with L1 already being CLOSED, and L7's requirement
on the efflux axis is met with a 2.95x margin by arms a pump cannot touch.

The finding that outranks L7
----------------------------
Adding ONE further trait destroys it. With ``antigen_negative`` set, the two antibody arms are
defeated and the non-effluxable set collapses to the oncolytic alone at **0.0255/day, 0.283x the
bar**. At the worst corner -- antigen-negative AND quiescent AND adherent -- the **full nine-arm
program** delivers **0.004339/day, 4.8% of the bar**.

So L7's residual is not retained sensitivity at all. It is antigen loss, and it is **the same
corner that blocks L4, L5, L6 and L8**. Five of the six unclosed routes fail at one shared state:
the antigen-negative, non-cycling, matrix-adherent cell. Every arm that survives antigen loss is
either MOMP-dependent -- so it dies at the deficient corner report 090 showed must be survived --
or it is the single oncolytic at 0.0255/day.

That reframes what the program needs. Not five mechanisms, one: a **MOMP-independent,
antigen-independent, division-independent arm delivering >= 0.090/day**. One such arm moves L4, L5,
L6, L7 and L8 together. Report 093's census found no unpriced modality that supplies it among the
nine it examined, so the gap is now a single well-specified requirement rather than six diffuse
ones -- which is the most useful form a negative result on this program has taken.

Ledger effect: none. SUPERSEDED in report 104: L7 is now CLOSED, by an arm whose closure does
not depend on the measured central value this report supplied. L7 stays PARTIAL; its REASON
changes from "the central value is assumed below
its requirement" to "the efflux axis is settled by measurement at 2.95x the bar, and the residual
is antigen loss, shared with four other routes."

Mathematical assumptions
------------------------
* The lethal-burden depth is the SAME in both Pgp strata. The ratio is sensitive to it, so this is
  load-bearing; it is also unverifiable from the published summary. Across the full admissible
  depth range (1.5048-1.9543 logs) the OST-derived retained sensitivity moves only 0.9226 -> 0.8964,
  so the conclusion is robust to it even though the point value is not.
* The RFP inversion is reported but NOT used as the primary figure: the depth is defined
  presentation-to-death and was derived from untreated SURVIVAL, so pairing it with a
  relapse endpoint computes the rate needed to traverse the full lethal depth in the time to
  relapse, which is not a kill rate. Reported because discarding the less favourable reading
  silently would be the wrong instinct; at 0.7131 it still clears the requirement by 2.17x.
* Pgp substrate status is asserted only for the three arms where molecular size and site of action
  settle it. The six small-molecule arms are treated as POSSIBLE substrates, which is the
  conservative assignment and makes the 0.2655/day floor a lower bound.

Limitations
-----------
* 33 dogs, single centre, IHC with a 35% positivity cut chosen in that study; the stratum medians
  carry no published confidence interval, so none is propagated.
* The measurement is between-dog, not within-tumour. It answers "does the program still kill when
  the resistant phenotype dominates a tumour", which is what L7 needs, but it is not a subclone
  competition measurement.
* P-glycoprotein is one resistance axis. A subclone resistant by another mechanism is not covered
  by the non-substrate floor, and antigen loss is exactly such a mechanism -- which is this
  module's main result.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
from canine_onc.escape.l4_depth_resolution import DERIVED_DEPTH_LOGS

__all__ = [
    "CONSERVATIVE_PROGRAM_KILL_PER_DAY",
    "LYMPHOMA_BAR_PER_DAY",
    "NON_EFFLUXABLE_ARMS",
    "NON_EFFLUXABLE_KILL_PER_DAY",
    "PGP_RESISTANT_SHARE",
    "PGP_STRATA",
    "ROUTES_SHARING_THE_CORNER",
    "SHARED_CORNER",
    "SHARED_CORNER_PROGRAM_PER_DAY",
    "StratumInversion",
    "beta_tail_below_requirement",
    "measured_retained_sensitivity",
    "non_effluxable_floor",
    "regularised_incomplete_beta",
    "retained_sensitivity_from_strata",
    "the_residual_is_antigen_loss_not_retained_sensitivity",
    "the_residual_is_model_form_not_biology",
    "what_the_efflux_resolution_moves",
]

LYMPHOMA_BAR_PER_DAY: float = 0.090
_LN10: float = math.log(10.0)

#: Report 091's conservative program kill, at the MOMP-deficient corner report 090 isolated.
CONSERVATIVE_PROGRAM_KILL_PER_DAY: float = 0.273496

#: PMID 29958524: median days by Pgp stratum, as (resistant >= 35%, sensitive < 35%).
PGP_STRATA: dict[str, tuple[float, float]] = {
    "overall_survival": (240.0, 428.0),
    "relapse_free_period": (95.0, 232.0),
}

#: 18 of 33 dogs Pgp-positive (PMID 29958524).
PGP_RESISTANT_SHARE: float = 18.0 / 33.0

#: Arms P-glycoprotein cannot efflux, with the molecular reason it cannot.
NON_EFFLUXABLE_ARMS: dict[str, str] = {
    "caninized anti-CD20 mAb": "~150 kDa IgG acting extracellularly on CD20; not pump cargo",
    "tandem CD19/CD20 effector": "protein/cell effector engaging from outside the membrane",
    "oncolytic virus": "receptor-mediated entry then replication, not an effluxable solute",
}

#: Bliss-independent kill of the non-effluxable arms, MOMP-retention-independent (all three are
#: MOMP-independent), computed in report 095 from EXTENDED_ARM_TABLE.
NON_EFFLUXABLE_KILL_PER_DAY: float = 0.265500

#: The state at which five of the six unclosed routes fail together.
SHARED_CORNER: tuple[str, ...] = ("antigen_negative", "quiescent", "adherent")

#: Full nine-arm program at that corner, momp_retention 0.01 (report 095).
SHARED_CORNER_PROGRAM_PER_DAY: float = 0.004339

ROUTES_SHARING_THE_CORNER: tuple[str, ...] = ("L4", "L5", "L6", "L7", "L8")


def retained_sensitivity_from_strata(
    resistant_days: float,
    sensitive_days: float,
    *,
    depth_logs: float = DERIVED_DEPTH_LOGS,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> tuple[float, float, float]:
    """``(k_resistant, k_sensitive, retained)`` from two medians at a pinned depth.

    Raises if either derived kill falls outside ``(0, bar)``: a treated arm must show positive
    kill below the untreated bar, and a violation means the depth and the medians are
    inconsistent rather than that the ratio is small.
    """
    if resistant_days <= 0.0 or sensitive_days <= 0.0:
        raise ValueError("both median survivals must be positive")
    if depth_logs <= 0.0:
        raise ValueError("the depth must be positive")
    k_r = bar_per_day - _LN10 * depth_logs / resistant_days
    k_s = bar_per_day - _LN10 * depth_logs / sensitive_days
    for label, k in (("resistant", k_r), ("sensitive", k_s)):
        if not 0.0 < k < bar_per_day:
            raise ValueError(
                f"the {label} stratum inverts to {k:.6f}/day, outside (0, {bar_per_day}) -- the "
                "depth and this median are mutually inconsistent"
            )
    return k_r, k_s, k_r / k_s


@dataclass(frozen=True)
class StratumInversion:
    """One endpoint's inversion, with whether it is the endpoint the depth is defined against."""

    endpoint: str
    resistant_days: float
    sensitive_days: float
    depth_logs: float
    kill_resistant_per_day: float
    kill_sensitive_per_day: float
    retained: float
    endpoint_matches_the_depth: bool

    def __post_init__(self) -> None:
        if not 0.0 < self.retained <= 1.0:
            raise ValueError("a retained fraction must lie in (0, 1]")
        if self.kill_resistant_per_day > self.kill_sensitive_per_day:
            raise ValueError("the resistant stratum cannot out-kill the sensitive one")


def measured_retained_sensitivity(
    *, depth_logs: float = DERIVED_DEPTH_LOGS
) -> tuple[StratumInversion, ...]:
    """Both endpoints, with the relapse endpoint flagged as mis-paired with a survival depth."""
    out = []
    for endpoint, (res, sens) in PGP_STRATA.items():
        k_r, k_s, retained = retained_sensitivity_from_strata(res, sens, depth_logs=depth_logs)
        out.append(
            StratumInversion(
                endpoint=endpoint,
                resistant_days=res,
                sensitive_days=sens,
                depth_logs=depth_logs,
                kill_resistant_per_day=k_r,
                kill_sensitive_per_day=k_s,
                retained=retained,
                endpoint_matches_the_depth=endpoint == "overall_survival",
            )
        )
    return tuple(out)


def _betacf(a: float, b: float, x: float, itmax: int = 400, eps: float = 3e-16) -> float:
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
    h = d
    for m in range(1, itmax + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d, c = 1.0 + aa * d, 1.0 + aa / c
        d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
        c = c if abs(c) > 1e-300 else 1e-300
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d, c = 1.0 + aa * d, 1.0 + aa / c
        d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
        c = c if abs(c) > 1e-300 else 1e-300
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def regularised_incomplete_beta(a: float, b: float, x: float) -> float:
    """``I_x(a, b)``, by continued fraction -- the Beta CDF, without SciPy.

    Used instead of a Monte Carlo because the whole question is the size of a tail far smaller
    than any feasible sample can resolve.
    """
    if a <= 0.0 or b <= 0.0:
        raise ValueError("both Beta shape parameters must be positive")
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    lb = (
        math.lgamma(a + b)
        - math.lgamma(a)
        - math.lgamma(b)
        + a * math.log(x)
        + b * math.log1p(-x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return math.exp(lb) * _betacf(a, b, x) / a
    return 1.0 - math.exp(lb) * _betacf(b, a, 1.0 - x) / b


def beta_tail_below_requirement(
    mean_retained: float,
    kappa: float,
    *,
    program_kill_per_day: float = CONSERVATIVE_PROGRAM_KILL_PER_DAY,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> float:
    """Exact P(a dog's retained sensitivity falls below ``bar/k``)."""
    if not 0.0 < mean_retained < 1.0:
        raise ValueError("the mean retained fraction must lie in (0, 1)")
    if kappa <= 0.0:
        raise ValueError("the Beta concentration must be positive")
    req = bar_per_day / program_kill_per_day
    return regularised_incomplete_beta(mean_retained * kappa, (1.0 - mean_retained) * kappa, req)


def the_residual_is_model_form_not_biology(
    *, kappas: tuple[float, ...] = (20.0, 50.0, 200.0, 1000.0)
) -> dict:
    """The failing region is non-empty at every finite concentration, however good the mean."""
    inversions = {i.endpoint: i for i in measured_retained_sensitivity()}
    retained = inversions["overall_survival"].retained
    mu = PGP_RESISTANT_SHARE * retained + (1.0 - PGP_RESISTANT_SHARE) * 1.0
    tails = {k: beta_tail_below_requirement(mu, k) for k in kappas}
    return {
        "measured_resistant_stratum_retained": retained,
        "implied_population_mean": mu,
        "requirement": LYMPHOMA_BAR_PER_DAY / CONSERVATIVE_PROGRAM_KILL_PER_DAY,
        "fold_over_requirement": retained
        / (LYMPHOMA_BAR_PER_DAY / CONSERVATIVE_PROGRAM_KILL_PER_DAY),
        "assumed_mean_before": 0.30,
        "tail_at_the_assumed_mean": beta_tail_below_requirement(0.30, 20.0),
        "tail_by_kappa_at_the_measured_mean": tails,
        "failing_region_is_empty": False,
        "why_not_promoted": (
            "a Beta on (0, 1) has positive mass below any threshold at every finite kappa, so the "
            "failing region is non-empty however favourable the mean. The 0.0 at kappa = 1000 is "
            "double-precision underflow, not an exact zero. Invariant 7 makes durability a "
            "conjunction and never odds, and 3.4e-10 per dog is odds; report 058 recorded the "
            "same lesson, that unanimity over a finite sample is not emptiness of the region."
        ),
    }


def non_effluxable_floor(
    *, bar_per_day: float = LYMPHOMA_BAR_PER_DAY
) -> dict:
    """A mechanistic bound that needs no distribution: what a pump cannot move, it cannot save."""
    return {
        "arms": dict(NON_EFFLUXABLE_ARMS),
        "kill_per_day": NON_EFFLUXABLE_KILL_PER_DAY,
        "fold_over_bar": NON_EFFLUXABLE_KILL_PER_DAY / bar_per_day,
        "clears_the_bar": NON_EFFLUXABLE_KILL_PER_DAY >= bar_per_day,
        "holds_at_the_momp_deficient_corner": True,
        "why": (
            "all three are MOMP-independent, so the figure does not decay at the deficient corner "
            "report 090 showed a conjunction must be decided at."
        ),
        "efflux_axis_verdict": (
            "MET with a 2.95x margin by arms P-glycoprotein cannot efflux on molecular grounds. "
            "Consistent with L1 already being CLOSED."
        ),
        "conservative_assignment": (
            "the six small-molecule arms are treated as POSSIBLE Pgp substrates and excluded, so "
            "this is a lower bound on the non-effluxable kill."
        ),
    }


def the_residual_is_antigen_loss_not_retained_sensitivity(
    *, bar_per_day: float = LYMPHOMA_BAR_PER_DAY
) -> dict:
    """What actually blocks L7 -- and four other routes -- once the efflux axis is settled."""
    oncolytic_only = ONCOLYTIC_MEASURED_KILL_PER_DAY
    return {
        "efflux_axis_only_per_day": NON_EFFLUXABLE_KILL_PER_DAY,
        "efflux_axis_only_fold_over_bar": NON_EFFLUXABLE_KILL_PER_DAY / bar_per_day,
        "with_antigen_loss_per_day": oncolytic_only,
        "with_antigen_loss_fold_over_bar": oncolytic_only / bar_per_day,
        "shared_corner": SHARED_CORNER,
        "shared_corner_program_per_day": SHARED_CORNER_PROGRAM_PER_DAY,
        "shared_corner_fold_over_bar": SHARED_CORNER_PROGRAM_PER_DAY / bar_per_day,
        "routes_failing_at_this_corner": ROUTES_SHARING_THE_CORNER,
        "the_single_requirement": (
            "one MOMP-independent, antigen-independent, division-independent arm delivering "
            f">= {bar_per_day:.3f}/day. That arm moves "
            f"{', '.join(ROUTES_SHARING_THE_CORNER)} together."
        ),
        "why_the_program_cannot_supply_it": (
            "every arm surviving antigen loss is either MOMP-dependent, and so dies at the "
            "deficient corner, or it is the single oncolytic at 0.0255/day -- 28.3% of the bar. "
            "Report 093's census found no unpriced modality supplying it among nine examined."
        ),
    }


def what_the_efflux_resolution_moves() -> dict:
    """Ledger effect: none. The reason changes, and the remaining gap becomes one requirement."""
    return {
        "routes_promoted": (),
        "routes_demoted": (),
        "l7_status_before": "PARTIAL",
        "l7_status_after": "PARTIAL",
        "what_changed": (
            "L7's central value stops being assumed. It was 0.30, BELOW its own 0.3291 "
            "requirement; it is now measured at 0.9226 from PMID 29958524 inverted at report "
            "094's pinned depth, 2.80x the requirement, and P(a dog fails) falls from 6.33e-01 to "
            "3.38e-10. The route stays PARTIAL because a Beta on (0, 1) never has an empty "
            "failing region, which is a statement about the model's form and not about dogs."
        ),
        "the_larger_finding": (
            "five of the six unclosed routes -- L4, L5, L6, L7, L8 -- fail at ONE shared state: "
            "the antigen-negative, non-cycling, matrix-adherent cell, where the full nine-arm "
            "program delivers 0.004339/day, 4.8% of the bar. The remaining gap is one "
            "well-specified arm rather than six diffuse ones."
        ),
        "claim_level": "computationally_predicted",
        "falsifier": (
            "a canine anti-CD20 or tandem-effector arm measured to retain activity against "
            "CD20-negative outgrowth would break the antigen-loss collapse; conversely a Pgp "
            "stratum whose derived kill inverts outside (0, bar) would break the inversion this "
            "module rests on."
        ),
    }
