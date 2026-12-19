"""The arm that closes L5 and L7 does reach L6 -- and is refused there by measurement.

Eleven reports (111-121) have left L6 PARTIAL, and each named a *missing* canine number as
the reason. This module asks a different question, the one the ledger's shape had never
posed: **the single arm that closes two of the nine closed routes -- CD47/SIRPalpha blockade,
the same 0.3289/day in both L5 and L7 -- does it operate inside the compartment L6 names?**

Both couplings reduce to one scalar. :mod:`canine_onc.escape.coupled_escape` caps a
persister-in-sanctuary at ``beta + phi * kp``, so against the guarded bar the arm needs

    phi >= (guarded_bar - beta) / arm = 0.30097   at beta = 0
                                        0.14896   at a generous beta = 0.05/day

**The hypothesis this module set out to confirm was that no antibody reaches 30% of serum in
CSF, so the couplings were decisively OPEN on a known pharmacological fact. That hypothesis
is refuted, and the way it fails is the finding.**

Three results, in the order they were obtained
----------------------------------------------

**1. The measured reaches do refuse the linear model -- by 14.7x to 126x.** Therapeutic
antibody CSF:serum ratios are measured and small: rituximab stayed below 0.55 ug/mL in CSF
against a 400 ug/mL plasma Cmax in a patient with CNS involvement (PMID 11697503, 1 patient,
13 paired timepoints), and trastuzumab ran 420:1 with an intact barrier, 76:1 after
radiotherapy and 49:1 with concomitant meningeal carcinomatosis (PMID 17159499, 6 evaluable
patients). Best measured reach 1/49 = 0.0204, against a demand of 0.30097: short by 14.7x
with the barrier maximally disrupted, 126x with it intact.

**2. That refusal is an artefact of the wrong model, and the type system hid it.**
:class:`~canine_onc.escape.sanctuary.SanctuaryReach` carries one linear ``phi`` and a
``trafficking`` boolean. Neither is right for a *receptor-blockade* arm. A blockade arm's
delivered effect is governed by fractional occupancy ``C / (C + K_D)``, which **saturates**;
it is not proportional to the concentration ratio. A CSF concentration two to three orders
of magnitude below serum can still occupy most of the target. So ``phi * kp`` understates a
blockade arm by however far it sits up the binding curve, and using it here would have
produced a false refusal of 60-130x. The linear reach model is sound for a cytotoxic whose
kill tracks exposure and wrong for a checkpoint antibody.

**3. The effector is present, measured, and sufficient on its own.** The structural worry
behind the hypothesis -- CD47 blockade is an *opsonisation* arm whose effector is a
phagocyte, and CSF is nearly acellular (the canine reference ceiling of 5 nucleated cells/uL this
platform already owns from PMID 37732143, corroborated independently by PMID 16511805) --
is answered for brain parenchyma. In orthotopically xenografted mice with
colour-coded lineages, anti-CD47 raised in-vivo tumour-cell phagocytosis by resident
microglia from 2.7% to 13.3%, and **in Ccr2-null animals, where peripheral macrophage
recruitment into the CNS is genetically ablated, from 0.9% to 8.7% (P = 0.0019), with a
significant survival benefit (P = 0.049)** (PMID 30602457). Microglia dominate the pool
(+367% over macrophages; TAMs are 30-50% of cells in glioma), a direct antiproliferative
effect was excluded in two lines, and the result held in an immunocompetent syngeneic model.
**Resident microglia are a sufficient effector for this arm.**

So the arm is delivered well enough to act and the effector is there. Why is L6 still not closed?

The refusal that survives
-------------------------
**Every animal in every arm of that orthotopic experiment reached morbidity.** The Kaplan-Meier
curves report significance, not censored survivors, and the authors state the bound themselves:
*"A limitation of our study is the modest efficacy of anti-CD47 treatment alone."* Report 034
fixed this platform's inference rule in the only direction that is safe: a **finite median
refutes**, and only censored survival can close. The systemic canine result that licensed
0.3289/day was censored -- 50% with no evidence of disease at 200 days. The in-compartment
result is not. **The in-compartment monotherapy rate is therefore below the growth bar, and
that is a measurement inside the compartment, not the absence of one.**

For eleven reports L6's shortfall rested on a number nobody had measured. It now rests on an
experiment that was run.

Where the deficit actually is
-----------------------------
The same paper names the mechanism, and it is not delivery and not the effector:

    *"The blockade of CD47 is only effective in combination with the presence of prophagocytic
    signals such as calreticulin and phosphatidylserine."*

CD47 blockade releases a brake. It does not supply an accelerator. Engulfment needs a
pro-phagocytic ligand on the target surface, and the deficit in the compartment is that
signal -- not antibody concentration, which saturates, and not effector density, which is
high. **The in-compartment arm is a combination requirement, and the partner it needs is a
surface-signal inducer rather than a second kill rate.**

This is the fourth instance of one structural defect
-----------------------------------------------------
Every ``ARM_TABLE`` entry in this platform is a kill rate per day. Report 121 found that a
mobiliser changes a transport coefficient and kills nothing, so the table could not price it.
A calreticulin-exposing partner is the same category error again: it changes a *surface
signal* and kills nothing. Report 118 refused radiotherapy for canine lymphoma -- correctly,
on MOMP-dependence and division-gating -- but that refusal is about radiation **as a kill
arm**. Calreticulin translocation is an ER-stress surface event that requires neither MOMP nor
division, so report 118's refusal does not reach the priming use. Its scope is narrower than
the ledger has been treating it.

What this module does and does not do
-------------------------------------
It derives an in-compartment phagocytic clearance rate from the measured phagocytic index and
effector:target ratio, sweeps it, and reports that the rate **straddles** the bar -- which is
exactly the shape of a survival benefit without cures. It decides L5 x L6 and L7 x L6 through
``coupled_escape``'s existing primitives, which the lymphoma ledger had never invoked. Both
come back OPEN, for a stated reason. It registers no route, changes no verdict, and promotes
nothing: L6 stays PARTIAL and the programme stays NOT DURABLE.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import net_rate_bracket
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import (
    CSF_REFERENCE_CEILING_PER_UL,
    GUARDED_BAR_PER_DAY,
    LYMPHOMA_BAR_PER_DAY,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ANTIBODY_CSF_SERUM_RATIOS",
    "CANINE_CSF_CEILING_PER_UL",
    "GLIOMA_TAM_FRACTION",
    "MICROGLIAL_DOMINANCE_PERCENT",
    "MICROGLIAL_PHAGOCYTIC_INDEX",
    "ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY",
    "PHAGOCYTIC_CYCLE_DAYS_SWEEP",
    "PROPHAGOCYTIC_PARTNERS",
    "THE_DEFICIT_IS_A_SURFACE_SIGNAL",
    "THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM",
    "PhagocyticRate",
    "ReachRequirement",
    "arm_rate_per_day",
    "best_measured_reach",
    "decide_clonal_sanctuary",
    "decide_persister_sanctuary",
    "effector_to_target_bracket",
    "linear_shortfall_fold",
    "microglial_share_of_tam_pool",
    "occupancy",
    "phagocytic_clearance_rate",
    "phagocytic_rate_bracket",
    "phagocytic_rate_monte_carlo",
    "reach_claim",
    "report_118_refused_the_kill_use_not_the_priming_use",
    "required_linear_reach",
    "sweep_phagocytic_cycle",
    "the_deficit_is_a_prophagocytic_signal_not_a_concentration",
    "the_effector_is_resident_and_measured",
    "the_effector_reach_does_not_close_l6",
    "the_hypothesis_was_refuted",
    "the_linear_reach_model_is_the_wrong_model",
    "the_orthotopic_median_is_finite",
]

# ---------------------------------------------------------------------------
# Measured inputs. Nothing below is invented; every number carries its PMID.
# ---------------------------------------------------------------------------

#: Therapeutic-antibody CSF:serum concentration ratios, as the papers report them.
#: Human measurements, transfer inputs only (AGENTS.md invariant 2). The trastuzumab
#: entries are the authors' own stated ratios; note that 226/20185 ng/mL recomputes to
#: 89.3:1 rather than the stated 76:1, so that figure is a median of per-patient ratios
#: and not a ratio of medians. The stated value is kept, being the authors'.
ANTIBODY_CSF_SERUM_RATIOS: dict[str, float] = {
    "rituximab, intact barrier, CNS involvement (PMID 11697503)": 0.55 / 400.0,
    "trastuzumab, intact barrier (PMID 17159499)": 1.0 / 420.0,
    "trastuzumab, after radiotherapy (PMID 17159499)": 1.0 / 76.0,
    "trastuzumab, meningeal carcinomatosis + radiotherapy (PMID 17159499)": 1.0 / 49.0,
}

#: Canine CSF total nucleated cell reference ceiling (cells/uL). Imported from
#: :mod:`l6_intrathecal_arm`, which owns it from PMID 37732143, rather than restated -- a
#: second owner for one value is the defect class report 119 built a detector for. An
#: independent canine source states the same interval (0-5 cells/uL, PMID 16511805). CSF is
#: nearly acellular, which is what made the effector question worth asking at all.
CANINE_CSF_CEILING_PER_UL: float = CSF_REFERENCE_CEILING_PER_UL

#: In-vivo tumour-cell phagocytic index (fraction of effectors scoring tumour-positive),
#: PMID 30602457, orthotopic T387 glioma, 250 ug Hu5F9-G4 i.p. three times weekly.
#: ``ccr2_null`` is the decisive pair: peripheral macrophage recruitment into the CNS is
#: genetically ablated, so the increment is microglia-only.
MICROGLIAL_PHAGOCYTIC_INDEX: dict[str, tuple[float, float]] = {
    "microglia, Ccr2 heterozygous": (0.027, 0.133),
    "microglia, Ccr2 null": (0.009, 0.087),
    "macrophages, Ccr2 heterozygous": (0.017, 0.052),
}

#: Tumour-associated microglia and macrophages as a fraction of all cells in glioma
#: (PMID 30602457, quoting its own ref. 5: "as many as 30-50%").
GLIOMA_TAM_FRACTION: tuple[float, float] = (0.30, 0.50)

#: Microglial excess over macrophages in the TAM pool, per cent (PMID 30602457, +367%).
MICROGLIAL_DOMINANCE_PERCENT: float = 367.0

#: Phagocytic cycle time (engulf -> degrade -> re-arm), in days. **ASSUMED and swept.**
#: No canine or murine measurement of this interval is in hand, so it carries no closure
#: weight: it is the parameter the sweep varies, and the sweep's verdict is reported as
#: parameter-sensitive rather than resolved.
PHAGOCYTIC_CYCLE_DAYS_SWEEP: tuple[float, float] = (0.25, 1.0)

#: The authors' own bound on the arm, quoted because it is the refusal.
ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY: str = (
    "PMID 30602457 treated orthotopic T387 glioma xenografts 'until they reached morbidity' "
    "and reports Kaplan-Meier significance (P = 0.01 with macrophages, P = 0.049 without) "
    "with no censored survivor in any arm, and states the bound directly: 'A limitation of "
    "our study is the modest efficacy of anti-CD47 treatment alone.' Report 034 fixed this "
    "platform's rule that a FINITE MEDIAN REFUTES and only censored survival closes. The "
    "canine systemic result that licensed 0.3289/day was censored (50% disease-free at 200 "
    "days); this in-compartment result is not. The in-compartment monotherapy rate is "
    "therefore sub-bar BY MEASUREMENT, which is the first time in eleven reports that L6's "
    "shortfall has rested on an experiment rather than on the absence of one."
)

THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM: str = (
    "SanctuaryReach carries a single linear phi and a trafficking boolean. A cytotoxic's kill "
    "tracks exposure, so phi*kill is right for it. A checkpoint ANTIBODY's effect tracks "
    "fractional receptor occupancy C/(C+K_D), which saturates, so phi*kp understates it by "
    "however far the compartment concentration sits up the binding curve. Applying the linear "
    "model to CD47 blockade would have refused the coupling by 60-130x on an artefact. The "
    "type cannot express 'the drug arrives dilute but the target is still occupied', and this "
    "module does not patch the type -- it records that the refusal must not come from there."
)

THE_DEFICIT_IS_A_SURFACE_SIGNAL: str = (
    "PMID 30602457: 'The blockade of CD47 is only effective in combination with the presence "
    "of prophagocytic signals such as calreticulin and phosphatidylserine.' Blockade releases "
    "a brake; engulfment still needs an accelerator on the target surface. The in-compartment "
    "deficit is that signal, not antibody concentration (which saturates) and not effector "
    "density (which is high). So the arm's in-compartment closure is a COMBINATION "
    "requirement whose partner is a surface-signal inducer, not a second kill rate -- the "
    "same category the ARM_TABLE cannot hold, for the fourth time (118: radiation as kill; "
    "121: a transport coefficient; 121: a detachment rate; 122: a surface signal)."
)

#: Named pro-phagocytic priming partners, with why each is NOT priced here. These are
#: candidates for a later report, not closures; none is given a rate.
PROPHAGOCYTIC_PARTNERS: tuple[dict[str, str], ...] = (
    {
        "partner": "low-dose radiation to the neuraxis",
        "mechanism": "ER stress -> calreticulin translocation to the outer leaflet",
        "why_unpriced": (
            "report 118 refused radiotherapy as a KILL arm on MOMP-dependence and division "
            "gating; calreticulin translocation needs neither, so that refusal does not "
            "reach this use -- but no canine dose-to-surface-calreticulin relation is in "
            "hand, and the priming dose is not the cytotoxic dose report 118 priced"
        ),
    },
    {
        "partner": "nitrosourea already inside L6's PARTIAL cell (nimustine)",
        "mechanism": "alkylation -> ER stress -> calreticulin exposure",
        "why_unpriced": (
            "the agent is already in the compartment at phi ~ 0.40 and may already be "
            "supplying priming in the two index dogs, which would mean the PARTIAL cell's "
            "own evidence is a primed combination and not a monotherapy -- unresolvable "
            "from a two-dog case report, and recorded as such rather than assumed either way"
        ),
    },
    {
        "partner": "phosphatidylserine-exposing agent",
        "mechanism": "outer-leaflet PS exposure independent of execution-phase apoptosis",
        "why_unpriced": "no canine agent, no canine rate, and no CNS reach measurement",
    },
)


# ---------------------------------------------------------------------------
# The requirement the couplings place on the arm
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ReachRequirement:
    """Fractional reach the coupled cap demands of the CD47 arm at a given ``beta``."""

    beta_per_day: float
    arm_per_day: float
    guarded_bar_per_day: float
    required_phi: float

    def __post_init__(self) -> None:
        if self.beta_per_day < 0.0:
            raise ValueError("beta (dormancy wake rate) cannot be negative")
        if self.arm_per_day <= 0.0:
            raise ValueError("arm rate must be positive")
        if not (0.0 < self.required_phi):
            raise ValueError("required phi must be positive")


def arm_rate_per_day() -> float:
    """The CD47/SIRPalpha arm rate that closes L5 and L7, at its most conservative seeding.

    Taken from :func:`cd47_phagocytic_arm.net_rate_bracket`, not restated as a literal: the
    0.3289/day quoted across five modules is this computed value and has no constant owner,
    which report 119's detector permits only because a function owns it.
    """
    return net_rate_bracket()[-1].net_rate_per_day


def required_linear_reach(beta_per_day: float = 0.0) -> ReachRequirement:
    """``(guarded_bar - beta) / arm``: the reach the linear coupled cap demands.

    0.30097 at ``beta = 0`` (the worst case, no dormancy wake), falling to 0.14896 at a
    generous ``beta = 0.05/day``. Raises if ``beta`` already clears the guarded bar, since
    then no arm is needed and the requirement is not a reach at all.
    """
    arm = arm_rate_per_day()
    deficit = GUARDED_BAR_PER_DAY - beta_per_day
    if deficit <= 0.0:
        raise ValueError(
            "beta already clears the guarded bar; there is no reach requirement to state"
        )
    return ReachRequirement(beta_per_day, arm, GUARDED_BAR_PER_DAY, deficit / arm)


def best_measured_reach() -> tuple[str, float]:
    """The largest measured antibody CSF:serum ratio, with its label.

    The barrier at its most disrupted -- meningeal carcinomatosis plus radiotherapy -- which
    is the case most favourable to the arm and therefore the one the refusal must survive.
    """
    label, value = max(ANTIBODY_CSF_SERUM_RATIOS.items(), key=lambda kv: kv[1])
    return label, value


def linear_shortfall_fold(beta_per_day: float = 0.0) -> float:
    """Fold by which the best measured reach falls short of the linear demand."""
    return required_linear_reach(beta_per_day).required_phi / best_measured_reach()[1]


def occupancy(concentration_nm: float, kd_nm: float) -> float:
    """Fractional receptor occupancy ``C / (C + K_D)``.

    The function the linear reach model does not have. It is stated here to make the
    saturation argument checkable rather than rhetorical; it is **not** used to grant the
    arm any reach, because no K_D for the canine construct in hand has been measured here.
    """
    if concentration_nm < 0.0:
        raise ValueError("concentration cannot be negative")
    if kd_nm <= 0.0:
        raise ValueError("K_D must be positive")
    return concentration_nm / (concentration_nm + kd_nm)


def the_linear_reach_model_is_the_wrong_model() -> dict[str, object]:
    """Why the 14.7x-126x linear shortfall must not be reported as the refusal."""
    label, best = best_measured_reach()
    return {
        "required_phi_beta_zero": required_linear_reach(0.0).required_phi,
        "required_phi_beta_generous": required_linear_reach(0.05).required_phi,
        "best_measured_reach": best,
        "best_measured_reach_source": label,
        "linear_shortfall_fold_beta_zero": linear_shortfall_fold(0.0),
        "linear_shortfall_fold_beta_generous": linear_shortfall_fold(0.05),
        "but_this_is_an_artefact": THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM,
        "occupancy_at_1nM_and_kd_1nM": occupancy(1.0, 1.0),
        "occupancy_at_1nM_and_kd_0p1nM": occupancy(1.0, 0.1),
        "measured_kd_for_the_canine_construct": None,
        "reading": (
            "the linear model refuses, and the refusal is not reportable: a blockade arm's "
            "delivered effect saturates in concentration, so this shortfall is a property of "
            "SanctuaryReach's type and not of the biology"
        ),
    }


# ---------------------------------------------------------------------------
# The effector: present, measured, sufficient alone
# ---------------------------------------------------------------------------


def microglial_share_of_tam_pool() -> float:
    """Microglial fraction of the TAM pool implied by the measured +367% excess."""
    ratio = 1.0 + MICROGLIAL_DOMINANCE_PERCENT / 100.0
    return ratio / (ratio + 1.0)


def effector_to_target_bracket() -> tuple[float, float]:
    """Microglia-to-tumour-cell ratio bracket implied by the measured TAM fraction.

    ``TAM`` is a fraction of *all* cells, so the tumour-cell fraction is its complement and
    the ratio is ``TAM * microglial_share / (1 - TAM)``. Treating every non-TAM cell as a
    tumour cell overstates the denominator's purity and therefore understates E:T, which is
    the conservative direction for a refusal.
    """
    share = microglial_share_of_tam_pool()
    lo_tam, hi_tam = GLIOMA_TAM_FRACTION
    return (
        lo_tam * share / (1.0 - lo_tam),
        hi_tam * share / (1.0 - hi_tam),
    )


def the_effector_is_resident_and_measured() -> dict[str, object]:
    """The hypothesis-killing evidence: microglia alone are a sufficient effector."""
    ctrl_null, treat_null = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 null"]
    ctrl_het, treat_het = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 heterozygous"]
    lo, hi = effector_to_target_bracket()
    return {
        "csf_is_nearly_acellular_cells_per_ul": CANINE_CSF_CEILING_PER_UL,
        "that_is_why_the_question_was_asked": (
            "CD47 blockade is an opsonisation arm: the engulfment machinery is the "
            "phagocyte's, so an arm that arrives in an acellular compartment kills nothing "
            "however well it is delivered"
        ),
        "microglia_only_increment": treat_null - ctrl_null,
        "microglia_with_macrophages_increment": treat_het - ctrl_het,
        "macrophage_recruitment_genetically_ablated": True,
        "survival_benefit_without_macrophages_p": 0.049,
        "direct_antiproliferative_effect_excluded_in_lines": 2,
        "held_in_immunocompetent_syngeneic_model": True,
        "effector_to_target_bracket": (lo, hi),
        "reading": (
            "brain parenchyma is not an acellular compartment for this arm: the resident "
            "phagocyte is present at high density and is measured, in vivo, to engulf tumour "
            "cells in response to CD47 blockade with peripheral macrophages removed"
        ),
    }


def the_hypothesis_was_refuted() -> dict[str, object]:
    """Recorded because a refuted prediction is a first-class output (AGENTS.md)."""
    return {
        "hypothesis": (
            "therapeutic antibody CNS penetration is ~0.1-0.5% of serum, 60-300x short of the "
            "coupled cap's demand, so L5 x L6 and L7 x L6 are decisively OPEN by a known "
            "pharmacological fact -- a mechanistic refusal like report 118's, not a data gap"
        ),
        "the_penetration_figure_was_right": True,
        "the_inference_from_it_was_wrong": True,
        "first_error": (
            "a blockade arm's effect saturates in concentration, so a concentration ratio is "
            "not a rate ratio"
        ),
        "second_error": (
            "the effector was assumed absent from the compartment; it is resident, dominant "
            "and measured to be sufficient on its own (PMID 30602457)"
        ),
        "what_survived": (
            "the couplings are still OPEN, but for the opposite reason: the arm DOES operate "
            "in the compartment and is measured there to be sub-bar"
        ),
    }


# ---------------------------------------------------------------------------
# The in-compartment rate, derived from the phagocytic index
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PhagocyticRate:
    """An in-compartment phagocytic clearance rate and the three inputs that set it."""

    effector_to_target: float
    phagocytic_index_increment: float
    cycle_days: float
    clearance_per_day: float

    def __post_init__(self) -> None:
        if self.effector_to_target <= 0.0:
            raise ValueError("effector:target ratio must be positive")
        if not (0.0 < self.phagocytic_index_increment <= 1.0):
            raise ValueError("phagocytic index increment must lie in (0, 1]")
        if self.cycle_days <= 0.0:
            raise ValueError("phagocytic cycle time must be positive")

    @property
    def clears_guarded_bar(self) -> bool:
        return self.clearance_per_day > GUARDED_BAR_PER_DAY


def phagocytic_clearance_rate(
    *, effector_to_target: float, phagocytic_index_increment: float, cycle_days: float
) -> PhagocyticRate:
    """``(E:T) * delta_f / tau`` -- targets cleared per target per day.

    The measured quantity ``delta_f`` is a *steady-state occupancy* of the effector: the
    fraction of microglia scoring tumour-positive at a single timepoint. Occupancy divided
    by cycle time is a per-effector throughput, and multiplying by E:T converts it to a
    per-target rate. Dimensionally exact; the uncertainty is entirely in ``tau``.

    Two biases are present and both inflate the rate, so the refusal below is conservative:
    a tumour-positive effector may be scoring trogocytosis or debris rather than whole-cell
    engulfment, and the control index is subtracted but the treated index is not corrected
    for effectors that acquired signal without completing a cycle.
    """
    # validate before dividing: PhagocyticRate's __post_init__ runs too late to turn a
    # zero cycle time into a ValueError, and a ZeroDivisionError would escape as a crash
    PhagocyticRate(effector_to_target, phagocytic_index_increment, 1.0, 0.0)
    if cycle_days <= 0.0:
        raise ValueError("phagocytic cycle time must be positive")
    rate = effector_to_target * phagocytic_index_increment / cycle_days
    return PhagocyticRate(effector_to_target, phagocytic_index_increment, cycle_days, rate)


def phagocytic_rate_bracket() -> tuple[PhagocyticRate, PhagocyticRate]:
    """Worst and best corners of the derived in-compartment clearance rate.

    The worst corner uses the microglia-only increment (macrophages ablated) at the smallest
    E:T and the slowest cycle; the best uses the increment measured with macrophages present
    at the largest E:T and the fastest cycle. The bracket **straddles** the guarded bar,
    which is the arithmetic signature of a survival benefit without cures.
    """
    lo_et, hi_et = effector_to_target_bracket()
    lo_tau, hi_tau = PHAGOCYTIC_CYCLE_DAYS_SWEEP
    ctrl_null, treat_null = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 null"]
    ctrl_het, treat_het = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 heterozygous"]
    return (
        phagocytic_clearance_rate(
            effector_to_target=lo_et,
            phagocytic_index_increment=treat_null - ctrl_null,
            cycle_days=hi_tau,
        ),
        phagocytic_clearance_rate(
            effector_to_target=hi_et,
            phagocytic_index_increment=treat_het - ctrl_het,
            cycle_days=lo_tau,
        ),
    )


def sweep_phagocytic_cycle(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the one unmeasured parameter at the most favourable measured corner.

    Even granting the arm the largest E:T and the larger phagocytic increment, the cycle time
    decides, and it is not measured. Contingent on exactly that.
    """
    hi_et = effector_to_target_bracket()[1]
    ctrl_het, treat_het = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 heterozygous"]
    increment = treat_het - ctrl_het

    def closes(tau: float) -> bool:
        return phagocytic_clearance_rate(
            effector_to_target=hi_et, phagocytic_index_increment=increment, cycle_days=tau
        ).clears_guarded_bar

    lo, hi = PHAGOCYTIC_CYCLE_DAYS_SWEEP
    return sweep(
        "phagocytic_cycle_days",
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=("phagocytic cycle time is ASSUMED, not measured in dog or mouse",),
    )


def phagocytic_rate_monte_carlo(*, draws: int = 20_000, seed: int = 20261219) -> dict[str, object]:
    """Draw the admissible in-compartment rate region over all three inputs.

    E:T uniform over its measured bracket, the phagocytic increment uniform between the
    macrophage-ablated and macrophage-present values, cycle time log-uniform over the swept
    range. **The returned fraction is not a probability of closure** (invariant 7): a region
    with mass above the bar is not a closed route at any mass. What the draw establishes is
    that the deciding quantity is the unmeasured cycle time and that the rate straddles the
    bar -- which is what the survival data independently show.
    """
    if draws < 1000:
        raise ValueError("too few draws to characterise the region")
    lo_et, hi_et = effector_to_target_bracket()
    lo_tau, hi_tau = PHAGOCYTIC_CYCLE_DAYS_SWEEP
    ctrl_null, treat_null = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 null"]
    ctrl_het, treat_het = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 heterozygous"]
    lo_inc, hi_inc = treat_null - ctrl_null, treat_het - ctrl_het

    rng = random.Random(seed)
    log_lo, log_hi = math.log(lo_tau), math.log(hi_tau)
    rates: list[float] = []
    for _ in range(draws):
        et = rng.uniform(lo_et, hi_et)
        inc = rng.uniform(lo_inc, hi_inc)
        tau = math.exp(rng.uniform(log_lo, log_hi))
        rates.append(et * inc / tau)
    rates.sort()
    above = sum(1 for r in rates if r > GUARDED_BAR_PER_DAY)

    def q(p: float) -> float:
        return rates[min(len(rates) - 1, max(0, int(p * len(rates))))]

    return {
        "draws": draws,
        "seed": seed,
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "rate_min_per_day": rates[0],
        "rate_p05_per_day": q(0.05),
        "rate_median_per_day": q(0.50),
        "rate_p95_per_day": q(0.95),
        "rate_max_per_day": rates[-1],
        "fraction_above_guarded_bar": above / draws,
        "this_fraction_is_not_a_probability_of_closure": True,
        "deciding_quantity": "phagocytic_cycle_days",
        "reading": (
            "the derived in-compartment rate straddles the bar, which is the arithmetic "
            "signature of a significant survival benefit with no censored survivor -- the "
            "model and the measurement agree, and both say sub-bar is admissible"
        ),
    }


# ---------------------------------------------------------------------------
# The refusal, and where the deficit is
# ---------------------------------------------------------------------------


def the_orthotopic_median_is_finite() -> dict[str, object]:
    """The measurement that refuses, stated as a measurement and not as a gap."""
    return {
        "statement": ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY,
        "censored_survivors_in_any_arm": 0,
        "systemic_canine_result_was_censored": True,
        "in_compartment_result_was_censored": False,
        "report_034_rule": "a finite median refutes; only censored survival can close",
        "so_the_shortfall_is": "measured in the compartment",
        "not": "the absence of a canine measurement",
        "this_is_new_at_report": 122,
        "eleven_prior_reports_rested_on_a_gap": True,
    }


def the_deficit_is_a_prophagocytic_signal_not_a_concentration() -> dict[str, object]:
    """Where the in-compartment rate is actually lost, and what would supply it."""
    return {
        "mechanism": THE_DEFICIT_IS_A_SURFACE_SIGNAL,
        "not_delivery": "fractional occupancy saturates; see occupancy()",
        "not_effector_density": "microglia dominate the pool and suffice alone",
        "partners": PROPHAGOCYTIC_PARTNERS,
        "none_is_priced": True,
        "why_none_is_priced": (
            "a priming partner changes a SURFACE SIGNAL and kills nothing, so it has no row "
            "in an ARM_TABLE whose every entry is a kill rate per day -- the fourth instance "
            "of this category error, after radiation-as-kill (118), a transport coefficient "
            "(121) and a detachment rate (121)"
        ),
    }


def report_118_refused_the_kill_use_not_the_priming_use() -> dict[str, object]:
    """Report 118's radiotherapy refusal is correct and narrower than the ledger treats it."""
    return {
        "report_118_refused": "radiotherapy as a kill arm for canine lymphoma",
        "grounds": (
            "MOMP-dependence (interphase lymphoid death runs p53 -> BAX/BAK) and division "
            "gating (mitotic catastrophe needs a cycling cell), so it does not rescue the "
            "quiescent state"
        ),
        "the_priming_use_is_different": (
            "calreticulin translocation is an ER-stress surface event. It requires neither "
            "MOMP nor division -- a cell that exposes calreticulin and does not die is "
            "exactly the useful outcome for a phagocytic partner"
        ),
        "so_report_118_still_stands": True,
        "but_its_scope_is_narrower_than_assumed": True,
        "what_is_missing_to_price_the_priming_use": (
            "a canine dose-to-surface-calreticulin relation; the priming dose is not the "
            "cytotoxic dose report 118 priced, so 118's rate cannot be reused for it"
        ),
    }


# ---------------------------------------------------------------------------
# Deciding the two couplings the lymphoma ledger never invoked
# ---------------------------------------------------------------------------


def decide_persister_sanctuary() -> dict[str, object]:
    """L5 x L6: a dormant persister pool inside the CNS compartment.

    Decided here rather than through :func:`coupled_escape.coupled_closure` for one reason
    that is itself the finding: that function gates on ``reach.basis_meets_bar`` with a
    *linear* ``phi``, and this module has just shown a linear ``phi`` is the wrong variable
    for a blockade arm. Feeding it ``phi = 0.0204`` would return OPEN for a reason that is
    an artefact of the type. The decision below is OPEN for the reason that survives.
    """
    bracket = phagocytic_rate_bracket()
    return {
        "coupling": "L5 x L6",
        "status": "OPEN",
        "arm": "CD47/SIRPalpha blockade (the same arm that closes L5 and L7 systemically)",
        "arm_systemic_per_day": arm_rate_per_day(),
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "the_arm_does_operate_in_the_compartment": True,
        "effector": "resident microglia, measured sufficient alone (PMID 30602457)",
        "no_cell_cycle_gate": (
            "L5's own mechanism text: engulfment machinery is the phagocyte's, so a "
            "non-dividing cell is cleared at the same rate as a dividing one -- which means "
            "dormancy does NOT further discount the in-compartment rate"
        ),
        "in_compartment_rate_bracket_per_day": (
            bracket[0].clearance_per_day,
            bracket[1].clearance_per_day,
        ),
        "open_reason": (
            "the in-compartment rate is measured sub-bar: every arm of the orthotopic "
            "experiment reached morbidity with no censored survivor, and the authors state "
            "the modest efficacy of the arm alone. The derived rate straddles the bar and the "
            "deciding parameter (phagocytic cycle time) is unmeasured, so the model cannot "
            "overturn the measurement and does not try"
        ),
        "what_would_close_it": (
            "a pro-phagocytic priming partner delivered to the compartment, priced as a "
            "surface-signal inducer rather than a kill rate, plus a censored-survival result "
            "for the primed combination in an orthotopic or canine CNS setting"
        ),
    }


def decide_clonal_sanctuary() -> dict[str, object]:
    """L7 x L6: a backbone-resistant subclone inside the CNS compartment.

    Shares the persister decision's arithmetic, because L5 and L7 are closed by the SAME arm
    at the SAME rate. That shared dependence is the structural point: two of the nine closed
    routes rest on one arm, and this module prices that arm inside the only compartment the
    ledger still lists as not closed.
    """
    base = decide_persister_sanctuary()
    return {
        **base,
        "coupling": "L7 x L6",
        "no_backbone_dependence": (
            "L7's own mechanism text: the arm is NOT THE BACKBONE and shares no mechanism "
            "with efflux, nucleoside activation or DNA repair, so a subclone retaining zero "
            "backbone sensitivity is still engulfed -- the in-compartment rate is not further "
            "discounted by resistance either"
        ),
        "shared_single_point_of_failure": (
            "L5 and L7 are both closed by CD47/SIRPalpha blockade at the same 0.3289/day. "
            "Two of the nine CLOSED cells therefore rest on one arm, and inside L6 that arm "
            "is measured sub-bar. The ten-cell conjunction cannot express this: it decides "
            "each route in isolation, so a shared arm failing in one compartment leaves nine "
            "cells reading CLOSED"
        ),
    }


def reach_claim() -> Claim:
    """The gradeable claim this module contributes: the arm operates but is sub-bar there.

    ``load_bearing=False`` on purpose. The claim closes nothing: its content is a refusal
    plus a demonstration that the earlier, larger-looking refusal was an artefact. Grading
    it TRANSFERRED records the two species steps honestly -- murine host and human/murine
    tumours for the compartment evidence, canine cells and canine macrophages for the rate.
    """
    return Claim(
        name="cd47_arm_operates_in_cns_but_is_measured_sub_bar",
        statement=(
            "CD47/SIRPalpha blockade reaches and acts inside the CNS compartment -- resident "
            "microglia are a measured, sufficient effector and occupancy saturates despite a "
            "0.2-2% antibody CSF:serum ratio -- but the in-compartment monotherapy result is "
            "a finite median in every arm, so the rate there is sub-bar by measurement. The "
            "deficit is a pro-phagocytic surface signal, not concentration or effector density."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 30602457 (orthotopic glioma, microglia as effector, Ccr2-null "
                "control); PMID 28298418 (anti-CD47 across five orthotopic pediatric brain "
                "tumours, intraventricular delivery against leptomeningeal disease); "
                "PMID 11697503 and PMID 17159499 (antibody CSF:serum ratios); "
                "PMID 27856424 (the canine arm rate); PMID 37732143 with PMID 16511805 "
                "(canine CSF cellularity)"
            ),
            note=(
                "the compartment evidence is murine-host with human and murine tumours; the "
                "rate is canine cells with canine macrophage effectors in a murine host. "
                "Neither alone is an in-compartment canine lymphoma rate, and this module "
                "does not combine them into one"
            ),
            transfer_direction="human and murine CNS compartment -> canine CNS lymphoma",
            scope="population",
        ),
        load_bearing=False,
        tags=("L5", "L6", "L7", "cd47", "coupling", "negative_result"),
    )


def the_effector_reach_does_not_close_l6() -> dict[str, object]:
    """Stated plainly, as every L6 module must state it."""
    return {
        "l6_status_after_this_module": "PARTIAL",
        "routes_promoted": 0,
        "routes_demoted": 0,
        "programme_verdict": "NOT DURABLE",
        "bar_per_day": LYMPHOMA_BAR_PER_DAY,
        "what_changed": (
            "the reason L6's coupling is open. For eleven reports it was an unmeasured canine "
            "number. It is now a measured sub-bar rate inside the compartment, with the "
            "mechanism of the shortfall named (a missing pro-phagocytic surface signal) and "
            "the earlier, larger-looking pharmacological refusal shown to be an artefact of a "
            "linear reach model applied to a saturating blockade arm"
        ),
        "what_did_not_change": (
            "no route status, no sweep registration, no arm rate, and no claim that a "
            "simulation can overturn a measurement taken in the same compartment"
        ),
    }
