"""The priming combination report 122 named had already been run, and it is priced here.

Report 122 ended with a specific, finite gap. CD47/SIRPalpha blockade *does* operate inside
the CNS compartment -- resident microglia are a measured, sufficient effector -- but its
in-compartment monotherapy rate is sub-bar, and the authors of that work named the mechanism
of the shortfall themselves: *"the blockade of CD47 is only effective in combination with the
presence of prophagocytic signals such as calreticulin and phosphatidylserine."* Blockade
releases a brake; it does not supply an accelerator.

Report 122 listed low-dose neuraxis radiation as the first candidate partner and left it
unpriced, noting that report 118's radiotherapy refusal is about radiation **as a kill arm**
and does not reach the priming use, because calreticulin translocation requires neither MOMP
nor division.

**That experiment exists.** PMID 40912739 (Lakshmanachetty et al., *J Immunother Cancer* 13(9),
2025) ran exactly it: fractionated radiotherapy plus anti-CD47 in orthotopic brain tumour
models, with the DAMP induction measured and the survival measured. This module prices it.

What the experiment measured
----------------------------
* Fractionated RT induced immunogenic cell death in human DMG and murine GBM lines with
  **dose-dependent increases in phosphatidylserine, calreticulin, HSP70/90 and HMGB1** -- the
  pro-phagocytic surface signals report 122 identified as the missing factor.
* RT and anti-CD47 each promoted macrophage phagocytosis in vitro, **synergistically when
  combined** (target:macrophage 2:1, PBMC- and bone-marrow-derived macrophages).
* In vivo, orthotopic, treatment from **day 18** to end of study: anti-CD47 at 16 mg/kg IP
  (anti-human, NSG hosts) or 32 mg/kg IP (clone MIAP410, C57BL/6 hosts), RT 1 Gy x 3 over two
  weeks (6 Gy total, NSG) or 3.3 Gy x 3 (10 Gy total, C57BL/6).

Median survival, control -> combination:

===========================  =======  ===========  ===================================
model                        control  combination  monotherapies
===========================  =======  ===========  ===================================
BT245 (DMG PDX, pons)           46 d        58 d   **no effect on tumour growth**
SU-DIPGXVII (DMG PDX, pons)    170 d       210 d   **no effect on tumour growth**
CT-2A (murine GBM, cortex)      36 d        72 d   RT 58 d, anti-CD47 57 d
===========================  =======  ===========  ===================================

How a median extension becomes a rate
--------------------------------------
Death at a fixed lethal burden reached by exponential net growth from the implant. Treatment
starts at ``t0``, so a treated animal grows at the control net rate ``g`` for ``t0`` days and
at ``g - k`` thereafter. Equating burden at death:

    g * T_c = g * t0 + (g - k) * (T_t - t0)

    =>  k = g * [1 - (T_c - t0) / (T_t - t0)]        with  g = L * ln10 / T_c

``L`` is the log-distance from implant to lethal burden. **Crediting the treatment only from
day 18 raises the implied kill** relative to the naive ``L*ln10*(1/T_c - 1/T_t)``, so the
correction is applied in the arm's favour and the refusals below survive it.

``L`` is the one unmeasured input, and it is not invented here: it is taken from this
platform's own ``LETHAL_BURDEN_SWEEP`` (2.5e8-2.5e9 cells) over ``CD47_ENGRAFTED_CELLS``
(1e5), which is **exactly the implant count this paper used**, giving 3.398-4.398 logs. That
bracket is a *disseminated* lymphoma burden; an intracranial tumour kills by mass effect at a
lower burden, which would lower ``L`` and lower the derived kill. Using the larger bracket is
generous to the arm in all three models.

The result
----------
Against the guarded bar of 0.0990/day:

===========================  =====================  ==========================
model                        derived kill (/day)    verdict
===========================  =====================  ==========================
BT245                        0.05103 - 0.06604      1.50-1.94x short
SU-DIPGXVII                  0.00959 - 0.01241      7.98-10.33x short
CT-2A                        0.14489 - 0.18753      clears by 1.46-1.89x
===========================  =====================  ==========================

**Both patient-derived models refuse, and the refusal is robust in ``L``.** To clear the bar
BT245 would need 6.59 logs of growth from 1e5 cells -- 3.9e11 cells inside a mouse brain --
and SU-DIPGXVII would need 35.08 logs, which is 1.2e40 cells. No physical lethal burden
rescues either.

The one model that clears is the one where the effect is least attributable to this arm
------------------------------------------------------------------------------------------
CT-2A differs from the two refusing models on three axes at once: immunocompetent C57BL/6
host rather than NSG, 10 Gy rather than 6 Gy, and a weaker antibody (the anti-mouse clone;
PMID 30602457 records that the anti-human mAb binds ~100-fold tighter, and NOD-SIRPalpha
polymorphism further favours the xenograft setting). The decisive tell is the monotherapy
pattern: **in both NSG models neither monotherapy affected tumour growth at all, while in
CT-2A both monotherapies extended median survival on their own** (58 d and 57 d from 36 d).
An effect that appears only once an adaptive immune system is present is most plausibly
carried by adaptive immunity -- which the lymphoma ledger already prices under **L9**, and
which must not be spent twice. Strip that contribution and what remains are the two models
that refuse.

So the combination is priced, in the compartment, and it is short
-----------------------------------------------------------------
This is the second consecutive report whose refusal rests on an experiment rather than on the
absence of one, and the first to price a *combination* there. It registers no route, promotes
nothing, and leaves L6 PARTIAL and the programme NOT DURABLE.

What it does change: report 122 said the missing factor was a pro-phagocytic surface signal
and named radiation as the candidate. The signal is confirmed induced, the synergy is
confirmed in vitro, and the in-vivo combination is now a measured quantity that falls 1.5-10x
short in the only two models where the axis is isolated. **The deficit is no longer unlocated
and no longer unmeasured; it is a 1.5-10x rate gap in a named combination.**
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import (
    CD47_ENGRAFTED_CELLS,
    LETHAL_BURDEN_SWEEP,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY, LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "COMBINATION_TREATMENT_START_DAY",
    "DAMPS_INDUCED_BY_FRACTIONATED_RT",
    "PRIMED_COMBINATION_MODELS",
    "THE_CLEARING_MODEL_IS_THE_CONFOUNDED_ONE",
    "THE_SIGNAL_REPORT_122_NAMED_IS_CONFIRMED_INDUCED",
    "CombinationModel",
    "DerivedKill",
    "decide_primed_combination",
    "delivered_kill_per_day",
    "derived_kill_bracket",
    "implied_lethal_burden_to_clear",
    "logs_bracket",
    "logs_required_to_clear_bar",
    "primed_combination_claim",
    "sweep_logs_to_lethal_burden",
    "the_combination_report_122_named_has_been_run",
    "the_monotherapy_pattern_locates_the_effect",
    "the_primed_combination_does_not_close_l6",
    "the_refusal_is_robust_in_the_unmeasured_log_distance",
]


@dataclass(frozen=True)
class CombinationModel:
    """One orthotopic model's measured medians and treatment context."""

    name: str
    control_median_days: float
    combination_median_days: float
    host: str
    radiotherapy_total_gy: float
    monotherapy_effect: str
    adaptive_immunity: bool

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("model name must not be blank")
        if self.control_median_days <= 0.0:
            raise ValueError("control median must be positive")
        if self.combination_median_days <= self.control_median_days:
            raise ValueError(
                "combination median must exceed the control median; a non-extension is not "
                "a treatment effect and cannot be inverted into a kill rate"
            )
        if self.radiotherapy_total_gy <= 0.0:
            raise ValueError("radiotherapy dose must be positive")
        if not self.monotherapy_effect.strip():
            raise ValueError("the monotherapy effect must be recorded, including 'no effect'")


@dataclass(frozen=True)
class DerivedKill:
    """A kill rate derived from a median extension, with the log distance it assumed."""

    model: str
    logs_to_lethal_burden: float
    control_net_per_day: float
    kill_per_day: float

    @property
    def clears_guarded_bar(self) -> bool:
        return self.kill_per_day > GUARDED_BAR_PER_DAY

    @property
    def shortfall_fold(self) -> float:
        """``guarded_bar / kill``; ``<= 1`` means the model clears."""
        return GUARDED_BAR_PER_DAY / self.kill_per_day


#: Day on which both anti-CD47 and the combination arms began, in every in-vivo model
#: (PMID 40912739). Crediting the treatment only from here raises the implied kill, so the
#: correction runs in the arm's favour.
COMBINATION_TREATMENT_START_DAY: float = 18.0

#: Damage-associated molecular patterns whose surface expression or release rose
#: dose-dependently with fractionated RT (PMID 40912739). The first two are exactly the
#: pro-phagocytic signals report 122 identified as the missing factor.
DAMPS_INDUCED_BY_FRACTIONATED_RT: tuple[str, ...] = (
    "phosphatidylserine",
    "calreticulin",
    "HSP70/90",
    "HMGB1",
)

#: The three orthotopic models with a measured control-versus-combination median
#: (PMID 40912739). SB28 is excluded: its monotherapies did not significantly extend median
#: survival and no control-versus-combination median pair is quoted for it, so there is
#: nothing to invert -- recorded here rather than silently dropped.
PRIMED_COMBINATION_MODELS: tuple[CombinationModel, ...] = (
    CombinationModel(
        name="BT245 (DMG patient-derived, pons)",
        control_median_days=46.0,
        combination_median_days=58.0,
        host="NSG",
        radiotherapy_total_gy=6.0,
        monotherapy_effect="no effect on tumour growth",
        adaptive_immunity=False,
    ),
    CombinationModel(
        name="SU-DIPGXVII (DMG patient-derived, pons)",
        control_median_days=170.0,
        combination_median_days=210.0,
        host="NSG",
        radiotherapy_total_gy=6.0,
        monotherapy_effect="no effect on tumour growth",
        adaptive_immunity=False,
    ),
    CombinationModel(
        name="CT-2A (murine GBM, syngeneic, frontal cortex)",
        control_median_days=36.0,
        combination_median_days=72.0,
        host="C57BL/6",
        radiotherapy_total_gy=10.0,
        monotherapy_effect="RT alone 58 d, anti-CD47 alone 57 d, both significant",
        adaptive_immunity=True,
    ),
)

THE_SIGNAL_REPORT_122_NAMED_IS_CONFIRMED_INDUCED: str = (
    "Report 122 located L6's in-compartment deficit in a missing pro-phagocytic surface "
    "signal and named low-dose radiation as the first candidate partner, unpriced. "
    "PMID 40912739 measures that signal being induced -- dose-dependent surface "
    "phosphatidylserine and calreticulin after fractionated RT in DMG and GBM lines -- and "
    "measures the phagocytic synergy with anti-CD47 that report 122 predicted. The "
    "prediction held. What fails is the magnitude in vivo, not the mechanism."
)

THE_CLEARING_MODEL_IS_THE_CONFOUNDED_ONE: str = (
    "CT-2A is the only one of the three that clears the bar, and it differs from the two "
    "that refuse on three axes at once: an immunocompetent C57BL/6 host instead of NSG, "
    "10 Gy instead of 6, and the weaker anti-mouse antibody (PMID 30602457 records the "
    "anti-human mAb binding ~100-fold tighter, with NOD-SIRPalpha polymorphism further "
    "favouring the xenograft setting). The monotherapy pattern is the tell: in BOTH NSG "
    "models neither monotherapy affected tumour growth, while in CT-2A each monotherapy "
    "extended median survival on its own. An effect that appears only once an adaptive "
    "immune system is present is most plausibly carried by adaptive immunity, which this "
    "ledger already prices under L9 and must not spend twice."
)


def logs_bracket() -> tuple[float, float]:
    """Log-distance from implant to lethal burden, from this platform's own constants.

    ``LETHAL_BURDEN_SWEEP`` over ``CD47_ENGRAFTED_CELLS``. The implant count is 1e5 in both
    the canine CD47 experiment this platform already prices and in PMID 40912739's PDX
    models, so no new constant is introduced. The bracket is a *disseminated* lymphoma lethal
    burden; an intracranial tumour kills at a lower burden, so this over-states ``L`` and
    therefore over-states every derived kill below -- generous to the arm in all three models.
    """
    lo, hi = LETHAL_BURDEN_SWEEP
    return (
        math.log10(lo / CD47_ENGRAFTED_CELLS),
        math.log10(hi / CD47_ENGRAFTED_CELLS),
    )


def delivered_kill_per_day(
    model: CombinationModel,
    logs_to_lethal_burden: float,
    *,
    treatment_start_day: float = COMBINATION_TREATMENT_START_DAY,
) -> DerivedKill:
    """Invert a median extension into the kill rate the combination delivered.

    ``k = g * [1 - (T_c - t0) / (T_t - t0)]`` with ``g = L * ln10 / T_c``. Raises if the
    treatment started at or after the control median, since then the control animals were
    already dead and the extension cannot be attributed to a rate.
    """
    if logs_to_lethal_burden <= 0.0:
        raise ValueError("log distance to the lethal burden must be positive")
    if treatment_start_day < 0.0:
        raise ValueError("treatment start day cannot be negative")
    if treatment_start_day >= model.control_median_days:
        raise ValueError(
            "treatment started at or after the control median; there is no control interval "
            "left to compare against and the extension cannot be inverted into a rate"
        )
    g = logs_to_lethal_burden * math.log(10.0) / model.control_median_days
    untreated_remaining = model.control_median_days - treatment_start_day
    treated_remaining = model.combination_median_days - treatment_start_day
    k = g * (1.0 - untreated_remaining / treated_remaining)
    return DerivedKill(model.name, logs_to_lethal_burden, g, k)


def derived_kill_bracket(model: CombinationModel) -> tuple[DerivedKill, DerivedKill]:
    """Worst and best derived kill over the platform's own lethal-burden bracket."""
    lo, hi = logs_bracket()
    return delivered_kill_per_day(model, lo), delivered_kill_per_day(model, hi)


def logs_required_to_clear_bar(
    model: CombinationModel, *, treatment_start_day: float = COMBINATION_TREATMENT_START_DAY
) -> float:
    """Log distance the model would need for its extension to imply a bar-clearing kill.

    The honest way to show a refusal is robust: rather than asserting a lethal burden, state
    what the measured extension would require and let the reader judge whether it is physical.
    BT245 needs 6.59 logs from 1e5 cells (3.9e11 cells inside a mouse brain); SU-DIPGXVII
    needs 35.08 (1.2e40 cells).
    """
    probe = delivered_kill_per_day(model, 1.0, treatment_start_day=treatment_start_day)
    return GUARDED_BAR_PER_DAY / probe.kill_per_day


def implied_lethal_burden_to_clear(model: CombinationModel) -> float:
    """Cell count the bar-clearing log distance implies, from the same 1e5 implant."""
    return CD47_ENGRAFTED_CELLS * 10.0 ** logs_required_to_clear_bar(model)


def sweep_logs_to_lethal_burden(
    model: CombinationModel, *, n: int = 2000, seed: int = 0
) -> RobustnessResult:
    """Sweep the one unmeasured input over the platform's own bracket.

    ROBUSTLY_OPEN for both patient-derived models and ROBUSTLY_CLOSED for CT-2A: a clean
    split, with the split falling exactly where the adaptive-immunity confound is.
    """
    lo, hi = logs_bracket()
    return sweep(
        f"logs_to_lethal_burden[{model.name}]",
        lo,
        hi,
        lambda logs: delivered_kill_per_day(model, logs).clears_guarded_bar,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the lethal intracranial burden is not measured; the bracket is this "
                "platform's disseminated lymphoma sweep, which over-states it and so "
                "over-states the kill"
            ),
        ),
    )


def the_combination_report_122_named_has_been_run() -> dict[str, object]:
    """Report 122's prediction, and which part of it held."""
    return {
        "report_122_predicted": (
            "the in-compartment deficit is a missing pro-phagocytic surface signal, not "
            "antibody concentration and not effector density; low-dose radiation is the "
            "first candidate partner and report 118's refusal does not reach the priming use"
        ),
        "the_mechanism_held": True,
        "damps_measured_induced": DAMPS_INDUCED_BY_FRACTIONATED_RT,
        "in_vitro_synergy_measured": True,
        "the_magnitude_did_not_hold": True,
        "statement": THE_SIGNAL_REPORT_122_NAMED_IS_CONFIRMED_INDUCED,
        "report_118_is_further_vindicated": (
            "radiation did the priming job report 118's kill-arm refusal left open, so that "
            "refusal was correctly scoped; what it could not do is supply the rate"
        ),
    }


def the_monotherapy_pattern_locates_the_effect() -> dict[str, object]:
    """Which model's clearing margin is attributable to the arm being priced."""
    return {
        "nsg_models_monotherapy_effect": tuple(
            m.monotherapy_effect for m in PRIMED_COMBINATION_MODELS if not m.adaptive_immunity
        ),
        "immunocompetent_model_monotherapy_effect": tuple(
            m.monotherapy_effect for m in PRIMED_COMBINATION_MODELS if m.adaptive_immunity
        ),
        "statement": THE_CLEARING_MODEL_IS_THE_CONFOUNDED_ONE,
        "already_priced_elsewhere_as": "L9 (immune evasion)",
        "so_the_clearing_margin_is": "not available to L6 without double-counting L9",
    }


def the_refusal_is_robust_in_the_unmeasured_log_distance() -> dict[str, object]:
    """The refusals do not depend on the one parameter that is not measured."""
    out: dict[str, object] = {"guarded_bar_per_day": GUARDED_BAR_PER_DAY, "models": {}}
    models: dict[str, object] = {}
    for m in PRIMED_COMBINATION_MODELS:
        lo, hi = derived_kill_bracket(m)
        models[m.name] = {
            "kill_bracket_per_day": (lo.kill_per_day, hi.kill_per_day),
            "clears_at_either_end": (lo.clears_guarded_bar, hi.clears_guarded_bar),
            "shortfall_fold_bracket": (hi.shortfall_fold, lo.shortfall_fold),
            "logs_required_to_clear": logs_required_to_clear_bar(m),
            "implied_lethal_burden_cells": implied_lethal_burden_to_clear(m),
            "adaptive_immunity": m.adaptive_immunity,
            "sweep_verdict": sweep_logs_to_lethal_burden(m).verdict.name,
        }
    out["models"] = models
    out["reading"] = (
        "both patient-derived models are ROBUSTLY_OPEN across the whole bracket and would "
        "need a non-physical lethal burden to clear; the only ROBUSTLY_CLOSED model is the "
        "immunocompetent one, whose margin belongs to L9"
    )
    return out


def decide_primed_combination() -> dict[str, object]:
    """The decision: the primed combination is priced in-compartment, and it is short."""
    isolated = [m for m in PRIMED_COMBINATION_MODELS if not m.adaptive_immunity]
    brackets = {m.name: derived_kill_bracket(m) for m in isolated}
    worst = min(b[0].kill_per_day for b in brackets.values())
    best = max(b[1].kill_per_day for b in brackets.values())
    return {
        "combination": "CD47/SIRPalpha blockade + fractionated radiotherapy (ICD priming)",
        "compartment": "L6, CNS, orthotopic",
        "status": "OPEN",
        "models_where_the_axis_is_isolated": tuple(m.name for m in isolated),
        "derived_kill_span_per_day": (worst, best),
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "shortfall_fold_span": (GUARDED_BAR_PER_DAY / best, GUARDED_BAR_PER_DAY / worst),
        "open_reason": (
            "in both models where the CD47 axis is isolated from adaptive immunity, the "
            "measured median extension inverts to a kill rate 1.5x to 10.3x below the "
            "guarded bar, and the refusal survives the whole lethal-burden bracket: clearing "
            "would require 6.59 logs of intracranial growth in BT245 and 35.08 in "
            "SU-DIPGXVII. The one model that clears has an intact adaptive immune system, "
            "both of its monotherapies worked on their own, and its margin is already priced "
            "under L9"
        ),
        "what_would_close_it": (
            "a censored-survival result -- survivors, not an extended finite median -- for "
            "the primed combination in a model where the CD47 axis is isolated, or a canine "
            "CNS lymphoma result of the same shape. Report 034's rule is unchanged: a finite "
            "median refutes however far it is extended"
        ),
        "and_what_would_not": (
            "a larger median extension. Extension is not eradication, and inverting a longer "
            "median still yields a rate; it is the rate that must clear the bar"
        ),
    }


def primed_combination_claim() -> Claim:
    """The gradeable claim: the named combination is measured in-compartment and is short."""
    return Claim(
        name="primed_cd47_combination_is_measured_sub_bar_in_the_cns_compartment",
        statement=(
            "Fractionated radiotherapy induces the pro-phagocytic surface signals "
            "(phosphatidylserine, calreticulin) whose absence report 122 identified as L6's "
            "in-compartment deficit, and synergises with anti-CD47 for phagocytosis in "
            "vitro. In vivo and orthotopic, the measured median extensions invert to a "
            "delivered kill of 0.0096-0.0660/day in the two models where the axis is "
            "isolated from adaptive immunity -- 1.5x to 10.3x below the guarded bar, "
            "robustly across the lethal-burden bracket."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 40912739 (fractionated RT + anti-CD47, DAMP induction, in-vitro "
                "synergy and orthotopic median survival in BT245, SU-DIPGXVII, CT-2A); "
                "PMID 30602457 (anti-human vs anti-mouse CD47 affinity, microglial effector); "
                "lethal-burden bracket and implant count from this platform's own "
                "cd47_phagocytic_arm"
            ),
            note=(
                "the inversion assumes exponential net growth to a fixed lethal burden with "
                "the treatment credited only from day 18; the log distance to that burden is "
                "not measured and is swept, and the bracket used over-states it. The disease "
                "is glioma, not canine lymphoma: this prices the ARM in the COMPARTMENT, not "
                "the disease"
            ),
            transfer_direction="murine and human orthotopic glioma -> canine CNS lymphoma",
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "L5", "L7", "cd47", "radiotherapy", "combination", "negative_result"),
    )


def the_primed_combination_does_not_close_l6() -> dict[str, object]:
    """Stated plainly, as every L6 module must state it."""
    return {
        "l6_status_after_this_module": "PARTIAL",
        "routes_promoted": 0,
        "routes_demoted": 0,
        "programme_verdict": "NOT DURABLE",
        "bar_per_day": LYMPHOMA_BAR_PER_DAY,
        "what_changed": (
            "the deficit is no longer unlocated and no longer unmeasured. Report 122 said the "
            "missing factor was a pro-phagocytic surface signal and named radiation as the "
            "candidate partner; the signal is confirmed induced, the synergy is confirmed in "
            "vitro, and the in-vivo combination is now a measured quantity that falls 1.5x to "
            "10.3x short in the only two models where the axis is isolated"
        ),
        "what_did_not_change": (
            "no route status, no sweep registration, no arm rate, and no transfer of a glioma "
            "kill rate into canine lymphoma as a closure"
        ),
        "two_reports_running": (
            "report 122 and this one both refuse on experiments that were run, rather than on "
            "the absence of data. That is the material change in L6's standing across "
            "reports 111-123"
        ),
    }
