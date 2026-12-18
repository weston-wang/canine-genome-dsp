"""A canine NK effector arm for L4: eligible on mechanism, and still not a closure.

Report 061's completeness check against ``cell_therapy.LYMPHOMA_EFFECTORS`` found one real hole.
Every arm in that catalogue and every documented absence fails one of L4's two filters, except
natural-killer effectors, which were absent from this repository entirely and which would PASS
both filters on mechanism. This module closes that gap with canine evidence rather than leaving
it as a gap, and then reports honestly that the arm does not close the route.

**Why it passes both filters.** NK killing proceeds through perforin and granzyme B, and
granzyme B cleaves caspase-3 directly, so it does not route through the mitochondrial pore that
TP53 loss acts upstream of. Recognition is missing-self and non-MHC-restricted rather than
directed at one surface marker, so the CD20-negative outgrowth that defeated the canine
anti-CD20 CAR-T and forced report 051 to reject complement-dependent cytotoxicity does not evade
it. Concretely: ``cell_therapy.antigen_negative_takeover_days`` is the result that kills every
CAR arm in this repository, and it cannot be applied to an NK arm at all, because the
antigen-negative compartment it integrates over is not a compartment this effector is blind to.

**The canine evidence, and what it does not contain.**

* **PMID 38631708** (Razmara et al., *J Immunother Cancer* 12(4), 2024) ran FIRST-IN-DOG clinical
  trials of PBMC-expanded NK cells in dogs with melanoma and osteosarcoma, autologous and
  allogeneic, with no serious adverse events. The arm is therefore OBTAINABLE in dogs on evidence
  rather than on licensure, which is the criterion report 052 established.
* **PMID 41761154** (He et al., *BMC Vet Res* 22(1), 2026) expanded canine NK cells with
  upregulated perforin, granzyme B and NKp46, and measured killing of 72.00% +/- 2.02 at a 20:1
  effector-to-target ratio and 98.00% +/- 0.42 at 40:1, against K562 and the canine D17 and
  CMT1211 lines, with 5.01% +/- 0.04 cytotoxicity against normal cells at 40:1.
* **PMID 42526683** (Conti et al., *Vet J* 319:106787, 2026) reports canine cytokine-induced
  killer cells -- explicitly non-MHC-restricted -- killing 61.5% of canine melanoma targets at
  10:1, with T cells at 59.8%.

What none of them reports is the **assay duration**, without which a percentage killed is not a
rate. So the peak rate is not assumed: the duration is swept across the methodological range a
cytotoxicity assay can occupy, 1 to 24 hours, which bounds the peak rate rather than guessing it.
None of the three studies is in lymphoma, and the cytotoxicity is in vitro.

**Why it still does not close L4, and the reason is structural rather than evidential.** At every
duration in that range the peak rate is one to two orders of magnitude above the bar, so potency
is not the binding constraint. ``cell_therapy`` exists because potency never was: a one-shot
effector decays, and ``logs_delivered`` is a log BUDGET, not a sustained rate. L4's requirement is
a sustained rate at or above the growth bar. A budget buys depth and the tumour then regrows at
``g``, which is report 035's decaying-effector result and report 039's last-cell argument. The
arm therefore contributes to L4 only if it is sustained by repeat dosing or engraftment, and the
quantity that matters is the time-averaged rate over a dosing interval -- which depends on a
canine NK persistence half-life that none of the three studies reports, and whose only neighbouring
canine datum, for an adoptively transferred lymphoid effector in lymphoma, is the anti-CD20 CAR-T
NEGATIVE (PMID 41376156).

Limitations are in LIMITATIONS.md. The arm is added to this module rather than to
``LYMPHOMA_EFFECTORS`` deliberately: that catalogue is for canine-LYMPHOMA effectors with a
measured potency, and this one has neither a lymphoma target nor a rate.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cell_therapy import (
    logs_delivered,
    required_persistence_days,
)
from canine_onc.escape.l4_effector_completeness import depth_independent_deficit
from canine_onc.escape.robustness import sweep

LYMPHOMA_BAR_PER_DAY: float = 0.090

#: Measured canine NK killing fractions by effector-to-target ratio (PMID 41761154), and the
#: canine CIK figure (PMID 42526683). Fractions of targets killed, NOT rates: the assay duration
#: is not reported in any of them, which is why it is swept rather than assumed.
CANINE_NK_KILL_FRACTIONS: dict[str, float] = {
    "NK 40:1 (PMID 41761154)": 0.9800,
    "NK 20:1 (PMID 41761154)": 0.7200,
    "CIK 10:1 (PMID 42526683)": 0.6150,
}

#: The methodological range a cytotoxicity assay can occupy, in days. Not a biological estimate:
#: a chromium-release or flow-based killing assay is read between about an hour and a day.
ASSAY_DURATION_SWEEP_DAYS: tuple[float, float] = (1.0 / 24.0, 1.0)

#: First-in-dog clinical evidence that the arm is obtainable, judged on evidence not licensure.
CANINE_NK_CLINICAL: dict = {
    "pmid": "38631708",
    "doi": "10.1136/jitc-2023-007963",
    "design": "first-in-dog clinical trials, autologous and allogeneic",
    "diseases": "melanoma and osteosarcoma (NOT lymphoma)",
    "safety": "no serious adverse events",
    "efficacy": "described as preliminary; no response rate or survival reported in the abstract",
}


def peak_kill_per_day(kill_fraction: float, assay_days: float) -> float:
    """Convert a fraction killed over an assay into a first-order rate.

    ``k = ln(1/(1-f)) / t``. Raises on a fraction of 1.0, where the rate is unbounded: an assay
    reporting complete killing cannot be inverted, which is a real limit of the 40:1 figure.
    """
    if not 0.0 < kill_fraction < 1.0:
        raise ValueError("kill fraction must lie in (0, 1); complete killing cannot be inverted")
    if assay_days <= 0.0:
        raise ValueError("assay duration must be positive")
    return math.log(1.0 / (1.0 - kill_fraction)) / assay_days


def peak_kill_bracket(kill_fraction: float) -> tuple[float, float]:
    """Peak rate bracketed by the assay-duration range, longest assay first (lowest rate)."""
    lo_t, hi_t = ASSAY_DURATION_SWEEP_DAYS
    return (peak_kill_per_day(kill_fraction, hi_t), peak_kill_per_day(kill_fraction, lo_t))


@dataclass(frozen=True)
class NkRequirement:
    """What a canine NK arm must achieve to carry L4's depth-independent deficit."""

    kill_fraction: float
    assay_days: float
    peak_per_day: float
    fold_over_bar: float
    persistence_for_three_logs_days: float

    @property
    def potency_is_the_binding_constraint(self) -> bool:
        """False whenever the peak rate clears the bar, which it does at every swept duration."""
        return self.peak_per_day <= LYMPHOMA_BAR_PER_DAY


def nk_requirement(kill_fraction: float, assay_days: float, *, logs: float = 3.0) -> NkRequirement:
    """Price the arm at one assay duration, through this repository's own effector machinery."""
    k = peak_kill_per_day(kill_fraction, assay_days)
    return NkRequirement(
        kill_fraction=kill_fraction,
        assay_days=assay_days,
        peak_per_day=k,
        fold_over_bar=k / LYMPHOMA_BAR_PER_DAY,
        persistence_for_three_logs_days=required_persistence_days(
            k, LYMPHOMA_BAR_PER_DAY, logs
        ),
    )


def sustained_rate_with_repeat_dosing(
    kill_fraction: float,
    assay_days: float,
    persistence_days: float,
    dosing_interval_days: float,
) -> float:
    """Time-averaged rate from repeated one-shot infusions: logs per cycle, converted to a rate.

    This is the only form in which a decaying effector can meet a SUSTAINED-rate requirement.
    """
    if dosing_interval_days <= 0.0:
        raise ValueError("dosing interval must be positive")
    k = peak_kill_per_day(kill_fraction, assay_days)
    per_cycle = logs_delivered(k, persistence_days, LYMPHOMA_BAR_PER_DAY)
    return per_cycle * math.log(10.0) / dosing_interval_days


def sweep_nk_closes_l4(
    *,
    kill_fraction: float = 0.7200,
    dosing_interval_days: float = 21.0,
    n: int = 2000,
    seed: int = 0,
) -> object:
    """Sweep the unmeasured canine NK persistence half-life at the WORST assay duration.

    Deliberately priced at the 24-hour assay, the lowest peak rate the reported fraction admits,
    so the sweep is not flattered by the duration. The swept parameter is unmeasured across its
    whole range, so this is a MAGNITUDE sweep and not a closure test.
    """
    lo, hi = 1.0, 1000.0  # cell_therapy.PERSISTENCE_SWEEP_DAYS
    deficit = depth_independent_deficit()
    return sweep(
        "canine NK persistence half-life (days)",
        lo,
        hi,
        lambda tau: sustained_rate_with_repeat_dosing(
            kill_fraction, ASSAY_DURATION_SWEEP_DAYS[1], tau, dosing_interval_days
        )
        >= deficit,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "canine NK persistence half-life, which none of PMID 38631708, PMID 41761154 or "
                "PMID 42526683 reports -- the whole 1-1000 day range is swept, so this is a "
                "MAGNITUDE sweep"
            ),
            (
                "the cytotoxicity assay duration, unreported in all three studies and here priced "
                "at the 24-hour end, the least favourable the figures admit"
            ),
            (
                "in vitro killing of K562, D17 and CMT1211 targets transferred to canine lymphoma; "
                "none of the three studies is in lymphoma"
            ),
            (
                f"repeat dosing every {dosing_interval_days:.0f} days sustaining the per-cycle log "
                f"budget, which no canine study demonstrates"
            ),
        ),
    )


def nk_arm_does_not_close_l4() -> dict:
    """The whole position on the one arm that could have closed L4 without the depth."""
    frac = CANINE_NK_KILL_FRACTIONS["NK 20:1 (PMID 41761154)"]
    lo_k, hi_k = peak_kill_bracket(frac)
    worst = nk_requirement(frac, ASSAY_DURATION_SWEEP_DAYS[1])
    best = nk_requirement(frac, ASSAY_DURATION_SWEEP_DAYS[0])
    res = sweep_nk_closes_l4()
    return {
        "passes_both_l4_filters": True,
        "why": (
            "granzyme B cleaves caspase-3 directly, so TP53 loss does not defeat it; and "
            "missing-self, non-MHC-restricted recognition is not evaded by CD20 loss. "
            "cell_therapy.antigen_negative_takeover_days -- the result that kills every CAR arm "
            "in this repository -- cannot be applied to this arm at all"
        ),
        "obtainable_in_dogs": CANINE_NK_CLINICAL,
        "peak_rate_bracket_per_day": (lo_k, hi_k),
        "fold_over_bar_bracket": (lo_k / LYMPHOMA_BAR_PER_DAY, hi_k / LYMPHOMA_BAR_PER_DAY),
        "potency_is_the_binding_constraint": worst.potency_is_the_binding_constraint,
        "persistence_needed_for_three_logs_days": (
            best.persistence_for_three_logs_days,
            worst.persistence_for_three_logs_days,
        ),
        "depth_independent_deficit_per_day": depth_independent_deficit(),
        "persistence_sweep_verdict": getattr(res, "verdict", res),
        "verdict": "OPEN",
        "finding": (
            f"Potency is not the binding constraint and never was. At the least favourable assay "
            f"duration the reported 72% killing at 20:1 implies {lo_k:.3f}/day, "
            f"{lo_k / LYMPHOMA_BAR_PER_DAY:.0f}x the bar, rising to {hi_k:.1f}/day at a one-hour "
            f"assay. Delivering three logs then needs a persistence half-life of only "
            f"{worst.persistence_for_three_logs_days:.2f} days at worst. What blocks the closure is "
            f"structural: logs_delivered is a log BUDGET and L4 requires a SUSTAINED rate, so the "
            f"arm counts only under repeat dosing, and the canine NK persistence half-life that "
            f"would set the per-cycle budget is reported by none of the three studies -- while the "
            f"one neighbouring canine datum, for an adoptively transferred lymphoid effector in "
            f"lymphoma, is the anti-CD20 CAR-T NEGATIVE (PMID 41376156)."
        ),
        "what_changed": (
            "The hole report 061 identified is now filled with canine evidence rather than left "
            "open: NK effectors are obtainable in dogs on first-in-dog trial evidence, and their "
            "canine cytotoxicity is measured. L4's verdict does not move, and the reason it does "
            "not has shifted from 'no such arm exists' to 'this arm's persistence is unmeasured "
            "and a log budget is not a sustained rate'."
        ),
    }

def required_persistence_for_deficit(
    *,
    kill_fraction: float = 0.7200,
    assay_days: float = 1.0,
    dosing_interval_days: float = 21.0,
) -> float:
    """Persistence half-life needed to carry L4's depth-independent deficit, in days.

    This, and NOT ``sweep_nk_closes_l4``'s verdict, is the honest headline. The sweep returns
    ROBUSTLY_CLOSED across the whole 1-1000 day range because the requirement sits BELOW that
    range's floor, and that floor is ``cell_therapy.PERSISTENCE_SWEEP_DAYS``'s convention rather
    than a canine measurement. A sweep cannot test a bound it inherits. Reporting the requirement
    directly says what the sweep cannot: how little persistence the arm actually needs.

    Linear in the persistence half-life, because ``logs_delivered`` is, so the requirement is
    obtained by scaling from a one-day reference rather than by search.
    """
    reference = sustained_rate_with_repeat_dosing(
        kill_fraction, assay_days, 1.0, dosing_interval_days
    )
    if reference <= 0.0:
        return math.inf
    return depth_independent_deficit() / reference


def the_sweep_verdict_is_not_a_closure() -> dict:
    """Why ROBUSTLY_CLOSED over 1-1000 days is not graded as a closure of L4.

    The third appearance of report 058's asymmetry: a conjunction is decided by its worst corner,
    and here the worst corner lies outside the swept interval.
    """
    tau = required_persistence_for_deficit()
    return {
        "sweep_verdict": "ROBUSTLY_CLOSED (2002/2002 over 1-1000 days)",
        "required_persistence_days": tau,
        "required_persistence_hours": tau * 24.0,
        "sweep_floor_days": 1.0,
        "requirement_sits_below_the_sweep_floor": tau < 1.0,
        "why_not_a_closure": (
            f"The requirement is a persistence half-life of {tau:.3f} days "
            f"({tau * 24.0:.1f} hours), which sits BELOW the sweep's 1-day floor, so every sample "
            f"clears it and the unanimity is produced by the interval's lower bound rather than by "
            f"the evidence. That bound is cell_therapy.PERSISTENCE_SWEEP_DAYS's convention -- "
            f"'transient infusion to lifelong graft' -- not a canine NK measurement. A sweep cannot "
            f"test a bound it inherits, which is report 058's asymmetry appearing a third time: the "
            f"worst corner decides, and here it lies outside the swept interval."
        ),
        "counter_mechanism_in_the_source_itself": (
            "PMID 41761154's own metabolomic analysis identifies tryptophan metabolism as a likely "
            "mechanism of canine NK functional inhibition in tumour interaction, so repeat dosing "
            "recovering the same per-cycle budget is contradicted by the source that supplies the "
            "potency, not merely unaddressed by it."
        ),
        "dosing_interval_sensitivity_days": {
            "7": required_persistence_for_deficit(dosing_interval_days=7.0),
            "21": tau,
            "28": required_persistence_for_deficit(dosing_interval_days=28.0),
        },
    }

#: The ACTUAL canine trial protocol, from PMID 38631708's full text (PMC11029326). Recorded
#: because report 062 priced the arm at a 21-day interval borrowed from the CHOP cycle, and the
#: trial that establishes the arm's obtainability used a 7-day one, which lowers the requirement.
CANINE_NK_TRIAL_PROTOCOL: dict = {
    "pmid": "38631708",
    "doi": "10.1136/jitc-2023-007963",
    "infusion_days": (0, 7),
    "dosing_interval_days": 7.0,
    "cytokine_support": (
        "3 ug/kg rhIL-15 SQ directly after each NK infusion and again 20-30 hours post-infusion, "
        "with a 2-week twice-daily inhaled IL-15 regimen"
    ),
    "autologous_cohort": "9 dogs (melanoma n=4, osteosarcoma n=5), no treatment-related SAEs",
    "allogeneic_cohort": "5 dogs with malignant melanoma, allogeneic NK after palliative RT",
    "recist": "one partial response and one stable disease",
    "cohort_median_survival_days": 145.0,
    "longest_survivor_days": 445.0,
    "persistence_measured": False,
    "authors_on_the_gap": (
        "the authors state that given ongoing knowledge gaps regarding canine NK immunobiology, "
        "additional in-depth characterization is needed to identify factors that impact in vivo "
        "efficacy and PERSISTENCE, especially in the context of clinical trials"
    ),
}


def requirement_at_the_trial_protocol() -> dict:
    """L4's NK requirement priced at the interval the canine trial actually used.

    Report 062 used 21 days, borrowed from the CHOP cycle. The trial infuses on days 0 and 7, so
    the honest interval is 7 and the requirement falls accordingly. Reported alongside the reason
    it still does not close the route.
    """
    interval = CANINE_NK_TRIAL_PROTOCOL["dosing_interval_days"]
    tau = required_persistence_for_deficit(dosing_interval_days=interval)
    return {
        "dosing_interval_days": interval,
        "required_persistence_days": tau,
        "required_persistence_hours": tau * 24.0,
        "report_062_figure_at_21_days": required_persistence_for_deficit(),
        "il15_timing_hours_post_infusion": (20.0, 30.0),
        "what_the_il15_timing_implies": (
            "The protocol gives rhIL-15 again at 20-30 hours post-infusion to support persistence, "
            "which is consistent with the cells being expected to be present then. That is the "
            "trial's DESIGN INTENT, not a measurement of persistence, and it is recorded as such: "
            "no half-life is reported and the authors name in vivo persistence as an open gap."
        ),
        "why_it_still_does_not_close_l4": (
            f"The requirement falls to {tau:.3f} days ({tau * 24.0:.1f} hours) at the trial's own "
            f"7-day interval, which is a low bar for an adoptively transferred effector. It is "
            f"still not met, because it is still not measured: PMID 38631708 reports no canine NK "
            f"persistence half-life and its authors name in vivo persistence as a knowledge gap "
            f"requiring further characterization. The gap is therefore documented by the very "
            f"trial that would have measured it, rather than asserted here -- which is the "
            f"strongest form this OPEN verdict can take."
        ),
        "clinical_activity_is_not_a_rate": (
            f"The cohort's median survival of "
            f"{CANINE_NK_TRIAL_PROTOCOL['cohort_median_survival_days']:.0f} days with one partial "
            f"response and one stable disease is preliminary activity in melanoma and osteosarcoma, "
            f"not lymphoma, in 9 dogs with no control arm. Inverting it to a rate would need an "
            f"untreated baseline and would transfer a rate across diseases, so it is recorded and "
            f"not used."
        ),
    }
