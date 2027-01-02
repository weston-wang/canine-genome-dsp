"""Persistence-limited immune effectors (CAR-T, redirected antibody, NK) priced at the bar.

Why this module exists
----------------------
``regimen_margin`` prices an agent as a constant ``potency x access x duty``. That is
defensible for a small molecule on a fixed schedule and **wrong for a cell therapy**,
whose killing is time-varying: effectors expand, peak, then contract. Pricing a CAR-T as
a constant rate either flatters it (if you use the peak) or buries it (if you use the
mean). So the immune and cell-therapy options were left out of the priced lymphoma
catalogue and survived only as prose inside OPEN cells -- named, but never run against
the 0.090/day bar. That is the gap this module closes.

The model
---------
Effector-mediated kill decays as the effector population contracts:

    k(t) = k_peak * 2**(-t / tau)             tau = persistence half-life, days

The antigen-POSITIVE compartment nets ``g - k(t)``; the antigen-NEGATIVE compartment
nets ``g``, because the effector is blind to it. Three results fall out, and all three
are structural rather than numerical.

**A. Total deliverable log-kill is bounded.**

    integral of k dt over (0, inf) = k_peak * tau / ln2
    L_max = k_peak * tau / (ln2 * ln10)

A one-shot effector has a finite log-kill budget. Potency and persistence trade linearly.

**B. Control is a window, and the persistence it needs explodes near the bar.**

``k(t) > g`` only while ``t < tau * log2(k_peak/g)``; after that the antigen-positive
compartment regrows. Net logs delivered inside that window, with ``x = k_peak / g``:

    dL = (g * tau / (ln2 * ln10)) * (x - 1 - ln x)
    tau_required(L) = L * ln2 * ln10 / (g * (x - 1 - ln x))

Near the bar ``x - 1 - ln x ~ (x-1)**2 / 2``, so **required persistence scales as
(x-1)^-2**. An effector 10% above the bar does not need 10x the persistence of one
comfortably above it -- it needs on the order of 100x. This is why "the antibody clears
the bar" (0.099 vs 0.090/day) is not the reassurance it looks like.

**C. Antigen loss is potency-independent -- the result that matters.**

If a fraction ``f_neg`` of cells lacks the antigen at a presenting burden ``N0``, that
compartment grows at ``g`` whatever the effector does, and returns to ``N0`` at

    t_return = ln(1 / f_neg) / g

``k_peak`` and ``tau`` **do not appear**. No amount of engineering the effector -- more
potent construct, better costimulation, longer persistence -- changes the time to
antigen-negative relapse. It is a structural escape, not a potency shortfall. This is
exactly what was measured: the first-in-canine anti-CD20 CAR-T drove CD20-NEGATIVE
outgrowth and did not persist (PMID 41376156), and CD20 loss with exons 4-5 absent is
observed in canine lymphoma (PMID 32002286).

The corollary is the design rule: an antigen-targeted monotherapy cannot close L2, and
the only closures are a second antigen-INDEPENDENT arm covering the negative compartment
above the bar (what the tandem CD19/CD20 construct attempts -- in vitro only, PMID
42480604) or ``f_neg = 0`` exactly, which the canine data refutes.

What is grounded and what is swept
----------------------------------
* ``g = 0.090/day`` -- the lymphoma growth bar, from ``regimen_margin._LYMPHOMA_BAR``.
* ``k_peak = 0.099/day`` for the caninized anti-CD20 antibody -- MEASURED (PMID
  38662527), the only canine-lymphoma immune effector potency that exists.
* ``tau`` -- **unmeasured in dogs**. The canine CAR-T report states persistence is
  limited without quantifying it (PMID 41376156), so tau is swept 1-1000 days (3
  decades), which brackets everything from a transient infusion to lifelong engraftment.
* ``f_neg`` -- antigen-negative fraction, swept 1e-4 to 0.5.

Assumptions, stated so they can be attacked
-------------------------------------------
* Exponential effector contraction with a single half-life. Real kinetics have an
  expansion phase first; adding it would RAISE early kill and shorten the window, so
  omitting it is generous to the therapy.
* Kill first-order in effector level, no saturation. ``immune_dynamics`` models the
  suppressive ceiling that caps this; including it only lowers k_peak.
* The antigen-negative compartment grows at the same ``g`` as the bulk. If antigen loss
  carries a fitness cost it grows slower -- but result C's independence from ``k_peak``
  survives any positive growth rate.
* This module prices the EFFECTOR ARM, not a program. It is reported at ledger level
  and attached to no route cell, for the reason report 034 gives.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.regimen_margin import _LYMPHOMA_BAR
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ANTIGEN_NEGATIVE_SWEEP",
    "LYMPHOMA_EFFECTORS",
    "PERSISTENCE_SWEEP_DAYS",
    "EffectorArm",
    "antigen_negative_takeover_days",
    "control_window_days",
    "effector_ledger",
    "logs_delivered",
    "max_log_kill",
    "required_persistence_days",
    "sweep_antigen_loss",
    "sweep_persistence",
]

PERSISTENCE_SWEEP_DAYS: tuple[float, float] = (1.0, 1000.0)
"""Effector persistence half-life, swept 3 decades: transient infusion to lifelong graft."""

ANTIGEN_NEGATIVE_SWEEP: tuple[float, float] = (1e-4, 0.5)
"""Baseline antigen-negative fraction, swept from one cell in 10,000 to half the tumour."""

_LN2 = math.log(2.0)
_LN10 = math.log(10.0)


def max_log_kill(peak_kill_per_day: float, persistence_half_life_days: float) -> float:
    """Result A: the total log-kill budget of a one-shot decaying effector, growth ignored."""
    if peak_kill_per_day <= 0 or persistence_half_life_days <= 0:
        raise ValueError("peak kill and persistence half-life must be positive")
    return peak_kill_per_day * persistence_half_life_days / (_LN2 * _LN10)


def control_window_days(peak_kill_per_day: float, persistence_half_life_days: float,
                        growth_bar_per_day: float) -> float:
    """Result B: how long ``k(t)`` stays above the bar. Zero if it never clears it."""
    if growth_bar_per_day <= 0:
        raise ValueError("growth bar must be positive")
    if peak_kill_per_day <= growth_bar_per_day:
        return 0.0
    return persistence_half_life_days * math.log2(peak_kill_per_day / growth_bar_per_day)


def logs_delivered(peak_kill_per_day: float, persistence_half_life_days: float,
                   growth_bar_per_day: float) -> float:
    """Net logs of burden reduction delivered inside the control window.

    ``dL = (g * tau / (ln2 * ln10)) * (x - 1 - ln x)`` with ``x = k_peak / g``.
    Zero when the effector never clears the bar: there is no window to integrate over.
    """
    if peak_kill_per_day <= growth_bar_per_day:
        return 0.0
    x = peak_kill_per_day / growth_bar_per_day
    return (growth_bar_per_day * persistence_half_life_days / (_LN2 * _LN10)) * (x - 1.0 - math.log(x))


def required_persistence_days(peak_kill_per_day: float, growth_bar_per_day: float,
                              logs: float) -> float:
    """Persistence half-life needed to deliver ``logs`` net logs. ``inf`` if sub-bar.

    Near the bar this scales as ``(x - 1) ** -2``: a 10% margin costs ~100x the
    persistence of a comfortable one. That quadratic blow-up, not the margin sign, is
    what makes a barely-supra-bar immune effector unusable.
    """
    if logs <= 0:
        raise ValueError("logs must be positive")
    if peak_kill_per_day <= growth_bar_per_day:
        return math.inf
    x = peak_kill_per_day / growth_bar_per_day
    return logs * _LN2 * _LN10 / (growth_bar_per_day * (x - 1.0 - math.log(x)))


def antigen_negative_takeover_days(antigen_negative_fraction: float,
                                   growth_bar_per_day: float) -> float:
    """Result C: days for the antigen-negative compartment to recreate the presenting burden.

    ``t = ln(1 / f_neg) / g``. Neither the effector's potency nor its persistence is an
    argument, because neither appears in the derivation: the effector cannot see this
    compartment at all.
    """
    if not 0.0 < antigen_negative_fraction < 1.0:
        raise ValueError("antigen-negative fraction must lie in (0, 1)")
    if growth_bar_per_day <= 0:
        raise ValueError("growth bar must be positive")
    return math.log(1.0 / antigen_negative_fraction) / growth_bar_per_day


@dataclass(frozen=True)
class EffectorArm:
    """A persistence-limited immune effector, with its provenance."""

    name: str
    peak_kill_per_day: float
    antigen_targeted: bool
    source: str
    grade: Grade
    caveat: str = ""

    def __post_init__(self) -> None:
        if self.peak_kill_per_day <= 0:
            raise ValueError(f"{self.name}: peak kill must be positive")
        if not self.source.strip():
            raise ValueError(f"{self.name}: an effector arm requires a provenance source")

    def margin_at_peak(self, growth_bar_per_day: float = _LYMPHOMA_BAR) -> float:
        """The margin at the effector's best moment. Everything after is worse."""
        return self.peak_kill_per_day - growth_bar_per_day

    def fold_over_bar(self, growth_bar_per_day: float = _LYMPHOMA_BAR) -> float:
        return self.peak_kill_per_day / growth_bar_per_day


LYMPHOMA_EFFECTORS: tuple[EffectorArm, ...] = (
    EffectorArm(
        name="caninized anti-CD20 mAb (1E4-cIgGB)",
        peak_kill_per_day=0.099,
        antigen_targeted=True,
        source="PMID:38662527",
        grade=Grade.MEASURED,
        caveat=(
            "CD21+ B-cells 0.04 (d7) -> 0.01 (d21) of baseline => ln(4)/14 = 0.099/day. "
            "This is a B-CELL DEPLETION rate in a normal compartment, used here as the "
            "effector's peak tumour-kill ceiling, which is generous. Trial-stage product."
        ),
    ),
)
"""Every canine-lymphoma immune effector with a measured potency. There is exactly one.

Deliberately absent, with reasons:

* **anti-CD20 CAR-T (canine)** -- no potency anchor. The one canine report is a measured
  NEGATIVE: no persistence and CD20-negative outgrowth (PMID 41376156).
* **tandem CD19/CD20 CAR** -- in vitro only, no canine patient data (PMID 42480604).
* **gilvetmab / c4G12 checkpoint antibodies** -- obtainable canine products with no
  canine LYMPHOMA data at all (``immune_coupling`` grades lymphoma DISEASE_REFUTED).
  A checkpoint antibody is also not an effector: it relieves a cap on one, so it has no
  stand-alone kill rate to price.
* **bendamustine lymphodepletion** -- a preconditioning step, not an effector; the
  11-dog pilot reports a short-term nodal decrease with persistence still limited
  (PMID 42969556).
* **dCelyvir oncolytic adenovirus** -- canine data is in high-grade glioma, not lymphoma
  (PMID 36600663); see ``trafficking_checkpoint``.

Adding any of these with an invented potency is what invariant 1 forbids, so the
catalogue abstains and the model instead reports what they would HAVE to achieve.
"""


def sweep_persistence(arm: EffectorArm, logs: float = 3.0, *,
                      growth_bar_per_day: float = _LYMPHOMA_BAR,
                      n: int = 2000) -> RobustnessResult:
    """Sweep the unmeasured persistence half-life; does the arm ever deliver ``logs``?"""
    lo, hi = PERSISTENCE_SWEEP_DAYS

    def closes(tau: float) -> bool:
        return logs_delivered(arm.peak_kill_per_day, tau, growth_bar_per_day) >= logs

    return sweep(
        f"{arm.name}: effector persistence half-life (days)", lo, hi, closes, n=n,
        contingent_on=("exponential-effector-contraction", "first-order-kill-in-effector-level"),
    )


def sweep_antigen_loss(arm: EffectorArm, *, growth_bar_per_day: float = _LYMPHOMA_BAR,
                       horizon_days: float = 365.0, n: int = 2000) -> RobustnessResult:
    """Sweep the antigen-negative fraction; is relapse pushed beyond ``horizon_days``?

    For an antigen-targeted arm the answer does not involve the arm. That is result C,
    and the sweep is here to demonstrate it rather than to discover it.
    """
    lo, hi = ANTIGEN_NEGATIVE_SWEEP

    def closes(f_neg: float) -> bool:
        return antigen_negative_takeover_days(f_neg, growth_bar_per_day) > horizon_days

    return sweep(
        f"{arm.name}: baseline antigen-negative fraction", lo, hi, closes, n=n,
        contingent_on=("antigen-negative-compartment-grows-at-the-bar",),
    )


def effector_ledger(arm: EffectorArm, *, logs: float = 3.0,
                    growth_bar_per_day: float = _LYMPHOMA_BAR) -> dict:
    """Price one effector arm at the bar and say what it would have to achieve."""
    tau_req = required_persistence_days(arm.peak_kill_per_day, growth_bar_per_day, logs)
    persistence = sweep_persistence(arm, logs, growth_bar_per_day=growth_bar_per_day)
    verdict = (
        f"ROBUSTLY_OPEN by model: at the measured peak kill {arm.peak_kill_per_day:.3f}/day "
        f"({arm.fold_over_bar(growth_bar_per_day):.2f}x the {growth_bar_per_day:.3f}/day bar) "
        f"no persistence half-life in {PERSISTENCE_SWEEP_DAYS[0]:.0f}-{PERSISTENCE_SWEEP_DAYS[1]:.0f} "
        f"days delivers {logs:.0f} logs; it would take {tau_req:.0f} days"
        if persistence.closed_fraction == 0.0 else
        "PARAMETER_SENSITIVE: closure turns on the unmeasured persistence half-life"
    )
    ledger: dict = {
        "effector": arm.name,
        "growth_bar_per_day": growth_bar_per_day,
        "peak_kill_per_day": arm.peak_kill_per_day,
        "fold_over_bar": arm.fold_over_bar(growth_bar_per_day),
        "margin_at_peak_per_day": arm.margin_at_peak(growth_bar_per_day),
        "required_persistence_days": tau_req,
        "persistence_sweep_verdict": persistence.verdict.name,
        "persistence_decades_swept": persistence.decades_swept,
        "logs_target": logs,
        "verdict": verdict,
        "claim": Claim(
            name=f"{arm.name} effector margin at the lymphoma bar",
            statement=(
                f"Under exponential effector contraction, {arm.name} at its measured peak "
                f"{arm.peak_kill_per_day:.3f}/day sits {arm.fold_over_bar(growth_bar_per_day):.2f}x "
                f"the {growth_bar_per_day:.3f}/day bar, and delivering {logs:.0f} logs inside the "
                f"control window would require a persistence half-life of {tau_req:.0f} days -- "
                f"because the requirement scales as (x-1)^-2 near the bar."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source=f"derivation:decaying-effector-control-window+{arm.source}",
                note=(
                    "Derived from a measured canine effector potency and a swept unmeasured "
                    "persistence; the sweep is unanimous across 3 decades."
                ),
            ),
        ),
    }
    if arm.antigen_targeted:
        loss = sweep_antigen_loss(arm, growth_bar_per_day=growth_bar_per_day)
        ledger["antigen_loss_sweep_verdict"] = loss.verdict.name
        ledger["antigen_negative_takeover_days_at_1pct"] = antigen_negative_takeover_days(
            0.01, growth_bar_per_day
        )
        ledger["antigen_loss_is_potency_independent"] = True
        ledger["antigen_loss_note"] = (
            "Result C: t_return = ln(1/f_neg)/g contains neither peak kill nor persistence, "
            "so no engineering of this arm closes L2. Measured in dogs: CD20-negative "
            "outgrowth under anti-CD20 CAR-T (PMID 41376156); CD20 exon 4-5 loss "
            "(PMID 32002286)."
        )
    return ledger
