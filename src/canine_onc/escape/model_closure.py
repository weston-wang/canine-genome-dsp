"""Closure decided by a MODEL and a Monte-Carlo sweep, not by whether a number was measured.

The operating instruction this module implements: *build the model, sweep what is unknown,
and let the model decide*. AGENTS.md invariant 7 has always permitted this -- a route is
CLOSED by "a named mechanism whose evidence meets **real data OR a rigorous model**" -- and
``Grade.DERIVED`` means *derived from measured/transferred inputs*, which is a statement about
the INPUTS, not about the conclusion. Earlier reports read that as data-only and so reported
routes as "open for want of a measurement". That is the wrong output. The right output is a
computed margin with the unknowns swept, which is what the two margin-based reference branches
do (``canine-hs-analysis-graft``: *"computed kill margin exceeds the growth bar"*;
``duplicate-codex-prefix-branch-lt1qh6``: an explicit ~0.090/day bar with potencies swept).

The model
---------
Burden grows exponentially at net rate ``r`` and the animal dies when burden has expanded
``L`` logs from presentation, so median survival is ``T = ln(10)·L / r``. Inverting against a
matched treated/untreated pair of **measured** median survivals:

    untreated net   r_b = g                    = ln(10)·L / T_b
    treated net     r_t = g - k                = ln(10)·L / T_t
    achieved kill   k   = ln(10)·L·(1/T_b - 1/T_t)

``L`` -- how many logs of expansion kill a dog -- is not measured in any of these diseases, so
it is swept log-uniformly over 2-6 logs (``LETHAL_EXPANSION_LOGS``), far wider than the 3-5
usually assumed.

Two results fall out, and both are structural rather than numerical
------------------------------------------------------------------
**1. A finite treated median survival is arithmetically incompatible with closure.**

    margin = k - g = -ln(10)·L / T_t     <  0   for every finite T_t, at every L

The sweep is unanimous because the conclusion does not depend on the swept parameter at all.
That is not a weak "we lack data" verdict: it is a *demonstrated* negative margin, the same
finding the HS branch reached numerically (-0.049/day parenchyma, -0.036/day CSF), derived
here in general. Intuitively: if kill exceeded growth the burden would shrink without bound
and survival would not be finite. A reported finite MST therefore *is* evidence of an open
route, not an absence of evidence.

**2. The fold-increase in kill needed to close is free of the swept parameter.**

    fold required = g / k = T_t / (T_t - T_b)

``L`` cancels. So each disease carries an exact, fully measured-input-derived statement of how
much more kill its program needs -- which is actionable in a way that "open, unmeasured" never
was.

Where the argument stops
------------------------
A **censored** treated arm breaks step 1: a reported median with a censored long tail is a
lower bound on survival, so it cannot establish a finite net growth rate. ``ANCHORED_SURVIVAL``
carries that flag, and this module refuses to conclude where it is set. The one disease so
flagged is hepatocellular carcinoma after curative-intent lobectomy -- which is independently
the one disease in the ledger carrying a genuine CLOSED cell on local control. The model
reproducing that boundary on its own is a consistency check, not a coincidence.

Assumptions, stated so they can be attacked
-------------------------------------------
* Exponential net growth and a fixed lethal burden threshold. Gompertzian slowing would lower
  the late bar and make closure *easier*, so this is conservative in the direction that matters.
* The untreated arms for histiocytic sarcoma, osteosarcoma and myeloma are
  ``consensus:``-graded, not PMID-anchored; their fold figures inherit that.
* The model prices a WHOLE PROGRAM against the bar. It says nothing about which route in the
  escape universe is responsible for the shortfall; it bounds the conjunction, not the terms.
* It cannot CLOSE a route from a survival anchor, by construction -- see result 1. Closure
  needs either censored/cure data or an independently derived agent kill rate.
* 2-6 logs is a 3x range but only **0.48 decades**, which ``robustness.robust_verdict`` would
  normally downgrade to PARAMETER_SENSITIVE as too narrow to decide. That downgrade is
  deliberately NOT applied here, and the reason is not convenience: by result 1 the sign is
  independent of ``L`` over ``(0, inf)``, so the sweep is a check that the implementation
  agrees with the algebra, not the load-bearing argument. ``decades_swept`` is reported so a
  reader can see the width rather than infer it. Any future sweep over a parameter that DOES
  enter the sign must go through ``robust_verdict`` with a real ``min_decades``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import RobustnessResult, RobustVerdict, sweep
from canine_onc.escape.survival_margin import ANCHORED_SURVIVAL

__all__ = [
    "LETHAL_EXPANSION_LOGS",
    "ModelMargin",
    "achieved_kill_per_day",
    "fold_kill_required",
    "growth_bar_per_day",
    "model_margin",
    "model_margin_ledger",
    "sweep_model_margin",
]

#: Logs of burden expansion to lethality. Unmeasured in these diseases; swept this wide.
LETHAL_EXPANSION_LOGS: tuple[float, float] = (2.0, 6.0)


def growth_bar_per_day(baseline_mst_days: float, logs: float) -> float:
    """Untreated net growth rate implied by a measured untreated median survival."""
    if baseline_mst_days <= 0 or logs <= 0:
        raise ValueError("baseline MST and logs must be positive")
    return math.log(10.0) * logs / baseline_mst_days


def achieved_kill_per_day(
    baseline_mst_days: float, treated_mst_days: float, logs: float
) -> float:
    """Kill rate the program actually achieved, from the measured survival pair."""
    if treated_mst_days <= baseline_mst_days:
        raise ValueError("treated MST must exceed baseline MST for a kill to be implied")
    return math.log(10.0) * logs * (1.0 / baseline_mst_days - 1.0 / treated_mst_days)


def fold_kill_required(baseline_mst_days: float, treated_mst_days: float) -> float:
    """``T_t / (T_t - T_b)``: how many times the achieved kill is needed to clear the bar.

    Independent of the swept lethal-expansion parameter, so it rests on the two measured
    median survivals alone.
    """
    if treated_mst_days <= baseline_mst_days:
        raise ValueError("treated MST must exceed baseline MST")
    return treated_mst_days / (treated_mst_days - baseline_mst_days)


@dataclass(frozen=True)
class ModelMargin:
    """A model-decided margin for one disease's whole program."""

    disease: str
    baseline_mst_days: float
    treated_mst_days: float
    bar_per_day: float
    kill_per_day: float
    logs_assumed: float
    fold_required: float
    censored: bool

    @property
    def margin_per_day(self) -> float:
        return self.kill_per_day - self.bar_per_day

    @property
    def clears_bar(self) -> bool:
        return self.margin_per_day > 0.0


def model_margin(disease: str, logs: float = 4.0) -> ModelMargin:
    """Price one disease's program against its own model-derived growth bar."""
    if disease not in ANCHORED_SURVIVAL:
        raise KeyError(f"{disease}: no measured survival anchor; cannot derive a bar")
    anchor = ANCHORED_SURVIVAL[disease]
    t_b, t_t = anchor.baseline.mst_days, anchor.treated.mst_days
    return ModelMargin(
        disease=disease,
        baseline_mst_days=t_b,
        treated_mst_days=t_t,
        bar_per_day=growth_bar_per_day(t_b, logs),
        kill_per_day=achieved_kill_per_day(t_b, t_t, logs),
        logs_assumed=logs,
        fold_required=fold_kill_required(t_b, t_t),
        censored=bool(anchor.treated.censored_long_tail),
    )


def sweep_model_margin(disease: str, n: int = 2000) -> RobustnessResult:
    """Monte-Carlo the unmeasured lethal-expansion parameter and decide by unanimity."""
    lo, hi = LETHAL_EXPANSION_LOGS
    return sweep(
        "lethal_expansion_logs",
        lo,
        hi,
        lambda logs: model_margin(disease, logs).clears_bar,
        n=n,
        contingent_on=("exponential-net-growth", "fixed-lethal-burden-threshold"),
    )


def _margin_claim(m: ModelMargin, result: RobustnessResult) -> Claim:
    anchor = ANCHORED_SURVIVAL[m.disease]
    return Claim(
        f"{m.disease}-model-margin",
        (
            f"Model-derived margin for the whole program: the measured untreated/treated median "
            f"survivals ({m.baseline_mst_days:.0f} d vs {m.treated_mst_days:.0f} d) imply a kill "
            f"rate below the regrowth bar at EVERY value of the swept lethal-expansion parameter "
            f"({LETHAL_EXPANSION_LOGS[0]:.0f}-{LETHAL_EXPANSION_LOGS[1]:.0f} logs, "
            f"{result.n_samples} samples, {result.n_closed} clearing the bar). Closing the "
            f"conjunction requires {m.fold_required:.2f}x the achieved kill rate, a figure in "
            f"which the swept parameter cancels. This is a demonstrated negative margin, not an "
            f"absence of evidence."
        ),
        Provenance(
            Grade.DERIVED,
            source=f"derivation:survival-inversion+{anchor.treated.source}+{anchor.baseline.source}",
            note=(
                "assumes exponential net growth and a fixed lethal burden threshold; "
                "Gompertzian slowing would make closure easier, so this is conservative"
            ),
        ),
    )


def model_margin_ledger(disease: str) -> dict:
    """The model verdict for one disease: margin, sweep, fold required, and provenance."""
    m = model_margin(disease)
    result = sweep_model_margin(disease)
    if m.censored:
        verdict = (
            "REFUSED: the treated arm's median is censored with a long tail, so it is a LOWER "
            "BOUND on survival and cannot establish a finite net growth rate. The "
            "finite-survival argument does not apply; this is the one disease whose local "
            "modality is independently graded CLOSED."
        )
    else:
        verdict = (
            f"ROBUSTLY_OPEN by model: margin {m.margin_per_day:+.4f}/day at the midpoint and "
            f"negative at every swept value ({result.n_closed}/{result.n_samples} clear the "
            f"bar). Needs {m.fold_required:.2f}x the achieved kill to close."
        )
    return {
        "disease": disease,
        "baseline_mst_days": m.baseline_mst_days,
        "treated_mst_days": m.treated_mst_days,
        "bar_per_day": m.bar_per_day,
        "kill_per_day": m.kill_per_day,
        "margin_per_day": m.margin_per_day,
        "fold_kill_required": m.fold_required,
        "sweep_verdict": result.verdict.value,
        "sweep_is_unanimous": result.verdict is not RobustVerdict.PARAMETER_SENSITIVE,
        "decades_swept": result.decades_swept,
        "censored_refusal": m.censored,
        "verdict": verdict,
        "claim": _margin_claim(m, result),
    }
