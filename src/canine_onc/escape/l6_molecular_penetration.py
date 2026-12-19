"""Penetration is a property of the molecule, not of the barrier -- and the sink eats the benefit.

Report 153 reduced the delivered-antagonist route to two blockers: the compartment penetration
coefficient (every dose is inverse-linear in it) and tolerability of near-total erythrocyte CD47
occupancy. Its one informative sweep, :func:`l6_dose_to_compartment.sweep_penetration_coefficient`,
returned PARAMETER_SENSITIVE. This module attacks that coefficient, and finds three things: one
hypothesis refuted, one import vindicated, and one quantitative structure that was not visible from
either report alone.

The hypothesis, and its refutation
----------------------------------
The nerve arm's compartment is behind the blood-**nerve** barrier, but every module that prices it
reads ``cd47_arm.cns_access = 0.002`` -- a coefficient derived from a **CNS** measurement. Report 150
closed a term by finding exactly this shape of error: a quantity imported from a setting where it
does not apply, in that case across tumour lineage. The hypothesis here was the barrier analogue --
that the blood-nerve barrier is materially leakier than the blood-brain barrier, so the nerve
compartment has been priced too pessimistically for seventeen reports.

**Refuted, by a measurement of both barriers in the same animals by the same method.** PMID 8202551
(Poduslo, Curran & Berg, PNAS 1994) measured the permeability coefficient-surface area product (PS)
with an i.v. bolus technique in normal adult rats:

- blood-nerve barrier, IgG: ``0.079 +/- 0.029 x 10^-6 ml.g-1.s-1``
- blood-nerve barrier, albumin: ``0.101 +/- 0.088 x 10^-6``
- blood-brain barrier, IgG and albumin across brain regions:
  ``0.028 +/- 0.017`` to ``0.151 +/- 0.035 x 10^-6``

The nerve value for IgG lies **inside** the brain range. :func:`the_nerve_is_not_leakier_than_the_brain`
computes that containment rather than asserting it. For an antibody the two barriers are
quantitatively equivalent, so using a CNS-derived coefficient for the nerve compartment is **not** a
scope error. The import was right. Its justification was never stated, and is stated here.

What this does NOT say is that ``0.002`` is the correct value. A PS is an influx clearance; the
platform's coefficient is a steady-state concentration ratio. These sources settle the **ratio**
between the two barriers, not the magnitude of either coefficient.

Penetration is a property of the molecule
------------------------------------------
The same measurement that refuted the hypothesis undermines the premise beneath it. In the same rats,
same method, same paper, PS across the blood-nerve barrier varies by **three orders of magnitude with
the molecule**: nerve growth factor 16.1-fold and transferrin 25.5-fold above albumin, and insulin
``33.190 +/- 2.053 x 10^-6 ml.g-1.s-1``, "a remarkable 329-fold increase compared with Alb", by
receptor-mediated transport. A barrier that passes insulin 329 times faster than albumin is not a
wall with one number on it.

And the relevant modification has been measured **on IgG itself**. PMID 8627316 (Poduslo & Curran,
J Neurochem 1996) covalently modified proteins with naturally occurring polyamines and re-measured PS
at both barriers in normal adult rats: putrescine-IgG gave an increase "that ranged from **111- to
349-fold** for nerve and different brain regions compared with native IgG". That is the molecule class
of the CV1-hIgG4 Fc fusion, at this barrier, with a named chemical modification and a measured
multiplier.

So report 153's penetration coefficient is not a fixed property of the compartment. It is a design
variable with a measured range of achievable values.

The structural result: the sink absorbs most of the benefit
------------------------------------------------------------
Applying the multiplier to report 153's own dose model gives the finding this module exists for.
The required total drug is ``free x (1 + sink / (free + IC50))`` -- report 153's identity, factored
here into :func:`sink_amplification` so the amplifier can be read on its own (a test proves the
factorisation agrees with report 153 at the shared coefficient, rather than duplicating it).

Raising penetration lowers ``free``, which lowers the dose -- but it also moves the system from the
regime where the sink is saturated into the regime where it is not, and in that second regime the
amplifier is at its **largest**:

===================== ============ ============== ================ =================
multiplier            free (nM)    total (nM)     dose (mg/kg)     dose reduction
===================== ============ ============== ================ =================
1 (native)            624.633      1368.40        28.483           1.00x
111 (measured floor)  5.627        497.59         10.357           2.75x
349 (measured ceil.)  1.790        285.75         5.948            4.79x
===================== ============ ============== ================ =================

**A 111- to 349-fold measured improvement in barrier penetration buys a 2.75- to 4.79-fold reduction
in dose.** Between 40 and 73 times the engineering benefit is absorbed by the erythrocyte CD47 sink,
because in the low-free regime the sink multiplies the requirement by
``1 + sink/IC50 = 256.9`` (:func:`the_low_free_amplifier`). The arm is not barrier-limited. It is
**sink-limited**, and a sink is not fixed by making the molecule better at crossing membranes.

That is a prediction with a mechanism: engineering an anti-CD47 agent for better nervous-system
penetration will not widen its therapeutic index, because the dose and the anemia are both set by
erythrocyte CD47, which the modification does not touch. Report 153 found the sink and the toxicity
are one binding event; this module shows that being one binding event also caps what any delivery
improvement can achieve.

What it does move, and what that is worth
------------------------------------------
:func:`minimum_penetration_that_clears_the_ceiling` bisects for the threshold: **4.56 x 10^-4**. The
stored 0.002 sits 4.39-fold above it, which is why the median corner clears; report 153's sweep
refused only because its bracket reaches down to ``1e-4``, below the threshold. Under the measured
multiplier the whole bracket moves to ``(1.11e-2, 1.0]`` and closes unanimously.

Report 150's rule then applies to this module against itself: **a bracket that cannot refuse measures
the stipulation, not the biology.** The modified-penetration sweep returns ROBUSTLY_CLOSED against a
*stipulated* 30 mg/kg ceiling with no canine dose-limiting toxicity behind it. So does
:func:`sweep_clearance_penalty`, which was written here as the informative one and is not: at the
111-fold floor even a hundredfold loss of plasma residence leaves the coefficient above the
threshold, and the penalty that would refuse is 487.8-fold -- a two-week half-life taken to about
forty minutes. Widening the bracket to reach that is the defect report 150 names, so
:func:`no_sweep_here_can_refuse` declares **both** sweeps uninformative and says plainly that this
module has none. What is informative is the threshold and the margin over it, and the remaining gap
is binary rather than continuous: whether a modified construct still binds its antigen.

Mathematical assumptions
------------------------
- The ratio of two PS values is taken as a multiplier on a steady-state concentration ratio. That
  holds only if efflux from the compartment is unchanged by the modification. **Load-bearing and
  unmeasured**; stated on the claim.
- A concentration ratio cannot exceed 1.0 without active concentration, so
  ``PENETRATION_COEFFICIENT_CAP`` is enforced on every computed coefficient.
- The clearance penalty enters as ``m_eff = m / c``: steady-state free concentration for a given dose
  rate falls linearly with clearance. ``c`` is swept over ``(1.0, 100.0)`` and is not measured.

Limitations
-----------
- **Rat, both papers.** No canine PS at either barrier for any of these molecules. The transfer is
  named on the claim and is not made silently.
- **Generic IgG, not an anti-CD47 agent.** PMID 8627316 modified human IgG, not a blocking antibody.
  Nothing here shows a polyamine-modified CV1-hIgG4 still binds canine CD47.
- **Covalent amine modification can destroy what the molecule is for.** Antigen binding and FcRn
  binding -- the latter being what gives an antibody its long half-life -- are both plausible
  casualties, and neither was assayed in these papers. This is the route's new, narrower gap.
- PMID 8028478 reports that *glycated* proteins had "significantly decreased circulating plasma
  half-lives". Whether polyamine modification does the same is not reported, which is why the
  clearance penalty is swept rather than assigned.
- The module moves no verdict. L6 remains PARTIAL and the programme remains NOT DURABLE.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_dose_to_compartment import (
    CD47_COPIES_SWEEP_PER_CELL,
    ERYTHROCYTE_COUNT_SWEEP_PER_L,
    MOLECULAR_WEIGHT_BRACKET_KDA,
    TOLERATED_DOSE_CEILING_MG_PER_KG,
    VOLUME_SWEEP_ML_PER_KG,
    dose_required_mg_per_kg,
    erythrocyte_cd47_sink_nm,
    plasma_required_at_penetration,
)
from canine_onc.escape.l6_measured_blockade_constant import CANINE_BLOCKADE_IC50_NM

__all__ = [
    "BARRIER_PS_UNITS",
    "BBB_PROTEIN_PS_RANGE",
    "BNB_ALBUMIN_PS",
    "BNB_IGG_PS",
    "BNB_INSULIN_PS",
    "CLEARANCE_PENALTY_SWEEP",
    "PENETRATION_COEFFICIENT_CAP",
    "POLYAMINE_IGG_MULTIPLIER_BRACKET",
    "REPORT_153_SWEEP_VOLUME_ML_PER_KG",
    "THE_ARM_IS_SINK_LIMITED_NOT_BARRIER_LIMITED",
    "THE_IMPORT_WAS_RIGHT_AND_THE_REASON_IS_NOW_STATED",
    "BarrierMeasurement",
    "compression_table",
    "decide_molecular_penetration",
    "dose_at_multiplier",
    "effective_multiplier",
    "measured_barrier_permeabilities",
    "minimum_penetration_that_clears_the_ceiling",
    "modified_penetration_coefficient",
    "molecular_penetration_claim",
    "no_sweep_here_can_refuse",
    "penetration_is_a_property_of_the_molecule",
    "penetration_monte_carlo",
    "sink_amplification",
    "stored_penetration_coefficient",
    "sweep_clearance_penalty",
    "the_low_free_amplifier",
    "the_nerve_is_not_leakier_than_the_brain",
    "the_sink_absorbs_most_of_the_benefit",
    "total_at_penetration",
    "what_the_permeability_measurements_do_not_show",
]


BARRIER_PS_UNITS: str = "ml.g-1.s-1"

#: Blood-nerve barrier PS for IgG in normal adult rat, PMID 8202551.
BNB_IGG_PS: float = 0.079e-6

#: Blood-nerve barrier PS for albumin in the same animals, PMID 8202551.
BNB_ALBUMIN_PS: float = 0.101e-6

#: Blood-nerve barrier PS for insulin in the same animals, PMID 8202551. Receptor-mediated.
BNB_INSULIN_PS: float = 33.190e-6

#: Blood-brain barrier PS range for IgG and albumin across brain regions, PMID 8202551.
BBB_PROTEIN_PS_RANGE: tuple[float, float] = (0.028e-6, 0.151e-6)

#: Fold increase in PS for putrescine-modified IgG over native IgG, nerve and brain, PMID 8627316.
POLYAMINE_IGG_MULTIPLIER_BRACKET: tuple[float, float] = (111.0, 349.0)


def stored_penetration_coefficient() -> float:
    """The coefficient every module that prices this arm reads from ``cd47_arm.cns_access``.

    Read, never redeclared. An earlier draft of this module held ``0.002`` as its own constant and
    the defect-class audit immediately reported a third owner of a quantity that already had one --
    the exact form report 140 tracks, introduced in a module written to correct another report.
    """
    from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access

    return cd47_arm_cns_access()


#: A steady-state concentration ratio cannot exceed plasma without active concentration.
PENETRATION_COEFFICIENT_CAP: float = 1.0

#: Fold increase in plasma clearance the modification might cost. Unmeasured; swept, not assigned.
CLEARANCE_PENALTY_SWEEP: tuple[float, float] = (1.0, 100.0)

#: The volume report 153's penetration sweep holds fixed. Read so this module's threshold explains
#: that sweep's verdict rather than a different corner's.
REPORT_153_SWEEP_VOLUME_ML_PER_KG: float = 100.0

THE_IMPORT_WAS_RIGHT_AND_THE_REASON_IS_NOW_STATED: str = (
    "Every module that prices the peripheral-nerve arm reads a CNS-derived penetration coefficient "
    "for a compartment behind the blood-NERVE barrier. Report 150 closed a term by finding that "
    "shape of error across tumour lineage, so the barrier analogue was worth testing. It is "
    "refuted: PMID 8202551 measured both barriers in the same rats by the same method and the "
    "blood-nerve PS for IgG (0.079e-6 ml.g-1.s-1) lies inside the blood-brain range for IgG and "
    "albumin (0.028e-6 to 0.151e-6). For an antibody the two barriers are equivalent, so the "
    "import is not a scope error. What was missing was the justification, not the value."
)

THE_ARM_IS_SINK_LIMITED_NOT_BARRIER_LIMITED: str = (
    "A measured 111- to 349-fold improvement in barrier penetration (PMID 8627316, putrescine-IgG) "
    "reduces the required dose only 2.75- to 4.79-fold, because the required total is "
    "free x (1 + sink/(free + IC50)) and lowering free moves the system into the regime where that "
    "amplifier is largest (1 + 747.24/2.92 = 256.9). Between 40 and 73 times the engineering "
    "benefit is absorbed by the erythrocyte CD47 sink. The arm is sink-limited, not "
    "barrier-limited, and the sink is untouched by making the molecule better at crossing "
    "membranes: report 153 showed the sink and the published anemia are one binding event, and "
    "that identity also caps what any delivery improvement can buy. Engineering an anti-CD47 agent "
    "for nervous-system penetration will not widen its therapeutic index."
)


@dataclass(frozen=True)
class BarrierMeasurement:
    """One PS measurement at one barrier for one molecule, as published."""

    barrier: str
    molecule: str
    ps_low: float
    ps_high: float
    source: str

    def __post_init__(self) -> None:
        if not self.barrier or not self.molecule:
            raise ValueError("barrier and molecule must be named")
        if not self.source:
            raise ValueError("a PS measurement must carry its source")
        if self.ps_low <= 0.0 or self.ps_high <= 0.0:
            raise ValueError("a PS must be positive")
        if self.ps_high < self.ps_low:
            raise ValueError("ps_high must not be below ps_low")

    @property
    def spans(self) -> bool:
        """Whether this entry is a range rather than a point estimate."""
        return self.ps_high > self.ps_low


def measured_barrier_permeabilities() -> tuple[BarrierMeasurement, ...]:
    """Every PS value this module reads, with the barrier, molecule and source on each."""
    return (
        BarrierMeasurement(
            barrier="blood-nerve",
            molecule="IgG",
            ps_low=BNB_IGG_PS,
            ps_high=BNB_IGG_PS,
            source="PMID 8202551",
        ),
        BarrierMeasurement(
            barrier="blood-nerve",
            molecule="albumin",
            ps_low=BNB_ALBUMIN_PS,
            ps_high=BNB_ALBUMIN_PS,
            source="PMID 8202551",
        ),
        BarrierMeasurement(
            barrier="blood-nerve",
            molecule="insulin",
            ps_low=BNB_INSULIN_PS,
            ps_high=BNB_INSULIN_PS,
            source="PMID 8202551",
        ),
        BarrierMeasurement(
            barrier="blood-brain",
            molecule="IgG and albumin, across brain regions",
            ps_low=BBB_PROTEIN_PS_RANGE[0],
            ps_high=BBB_PROTEIN_PS_RANGE[1],
            source="PMID 8202551",
        ),
    )


def the_nerve_is_not_leakier_than_the_brain() -> dict[str, object]:
    """Refute the hypothesis by computing the containment, not by asserting it."""
    low, high = BBB_PROTEIN_PS_RANGE
    inside = low <= BNB_IGG_PS <= high
    return {
        "hypothesis": (
            "the blood-nerve barrier is materially leakier than the blood-brain barrier, so a "
            "CNS-derived coefficient prices the nerve compartment too pessimistically"
        ),
        "bnb_igg_ps": BNB_IGG_PS,
        "bbb_protein_ps_range": BBB_PROTEIN_PS_RANGE,
        "nerve_value_lies_inside_the_brain_range": inside,
        "ratio_to_brain_midpoint": BNB_IGG_PS / math.sqrt(low * high),
        "same_animals_same_method": True,
        "source": "PMID 8202551 (Poduslo, Curran & Berg, PNAS 1994)",
        "verdict": "HYPOTHESIS REFUTED" if inside else "HYPOTHESIS SUPPORTED",
        "what_is_settled": "the ratio between the two barriers for an antibody, which is about one",
        "what_is_not_settled": (
            "the magnitude of either coefficient: a PS is an influx clearance and the platform's "
            "0.002 is a steady-state concentration ratio, so these sources do not confirm that "
            "value"
        ),
    }


def penetration_is_a_property_of_the_molecule() -> dict[str, object]:
    """The same paper that refuted the hypothesis undermines the premise beneath it."""
    return {
        "at_the_blood_nerve_barrier": {
            "insulin_over_albumin": BNB_INSULIN_PS / BNB_ALBUMIN_PS,
            "insulin_fold_as_published": 329.0,
            "ngf_fold_over_albumin_as_published": 16.1,
            "transferrin_fold_over_albumin_as_published": 25.5,
            "mechanism_for_insulin": "receptor-mediated transport",
            "source": "PMID 8202551",
        },
        "modification_measured_on_igg_itself": {
            "modification": "covalent putrescine (polyamine) conjugation",
            "fold_increase_bracket": POLYAMINE_IGG_MULTIPLIER_BRACKET,
            "tissues": "nerve and different brain regions",
            "species": "normal adult rat",
            "source": "PMID 8627316 (Poduslo & Curran, J Neurochem 1996)",
        },
        "consequence": (
            "the penetration coefficient is not a fixed property of the compartment; it is a design "
            "variable with a measured range of achievable values"
        ),
        "so_report_153s_blocker_is": "a property of the chosen molecule, not of the sanctuary",
    }


def effective_multiplier(raw_multiplier: float, clearance_penalty: float) -> float:
    """Permeability gain net of any loss of plasma residence.

    Steady-state free plasma concentration for a given dose rate falls linearly with clearance, so a
    modification that raises PS ``m``-fold and clearance ``c``-fold delivers ``m / c``.
    """
    if raw_multiplier <= 0.0:
        raise ValueError("the permeability multiplier must be positive")
    if clearance_penalty < 1.0:
        raise ValueError("a clearance penalty below 1.0 would be a clearance benefit, not measured")
    return raw_multiplier / clearance_penalty


def modified_penetration_coefficient(
    raw_multiplier: float, clearance_penalty: float = 1.0
) -> float:
    """The stored coefficient scaled by the net multiplier, capped at unity.

    The cap is enforced here and not merely declared: a steady-state concentration ratio above 1.0
    would require active concentration into the compartment, which nothing in these sources shows.
    """
    scaled = stored_penetration_coefficient() * effective_multiplier(
        raw_multiplier, clearance_penalty
    )
    return min(scaled, PENETRATION_COEFFICIENT_CAP)


def sink_amplification(free_nm: float, sink_nm: float) -> float:
    """``1 + sink/(free + IC50)`` -- report 153's total, factored so the amplifier can be read.

    Report 153 computes ``free + sink * free/(free + IC50)``. That equals ``free`` times this
    factor; a test proves the two agree at the stored coefficient rather than this module carrying a
    second copy of the identity. The factor is the point: it is **largest** when ``free`` is small,
    which is the regime a good penetration agent puts you in.
    """
    if free_nm <= 0.0:
        raise ValueError("free concentration must be positive")
    if sink_nm < 0.0:
        raise ValueError("sink cannot be negative")
    return 1.0 + sink_nm / (free_nm + CANINE_BLOCKADE_IC50_NM)


def total_at_penetration(sink_nm: float, penetration: float) -> float:
    """Total drug required, in nM, at an arbitrary penetration coefficient."""
    free = plasma_required_at_penetration(penetration)
    return free * sink_amplification(free, sink_nm)


def dose_at_multiplier(
    raw_multiplier: float,
    *,
    clearance_penalty: float = 1.0,
    count_per_l: float = 9.0e12,
    copies_per_cell: float = 5.0e4,
    molecular_weight_kda: float = 138.76712328767124,
    volume_ml_per_kg: float = 150.0,
) -> dict[str, float]:
    """Dose at a given permeability multiplier, at report 153's demanding corner by default."""
    penetration = modified_penetration_coefficient(raw_multiplier, clearance_penalty)
    sink = erythrocyte_cd47_sink_nm(count_per_l, copies_per_cell)
    free = plasma_required_at_penetration(penetration)
    total = free * sink_amplification(free, sink)
    return {
        "raw_multiplier": raw_multiplier,
        "clearance_penalty": clearance_penalty,
        "penetration": penetration,
        "free_nm": free,
        "sink_nm": sink,
        "amplifier": sink_amplification(free, sink),
        "total_nm": total,
        "dose_mg_per_kg": dose_required_mg_per_kg(
            total, molecular_weight_kda, volume_ml_per_kg
        ),
    }


def compression_table() -> tuple[dict[str, float], ...]:
    """Dose against multiplier at the demanding corner, with the compression factor on each row."""
    baseline = dose_at_multiplier(1.0)["total_nm"]
    rows: list[dict[str, float]] = []
    for multiplier in (1.0, POLYAMINE_IGG_MULTIPLIER_BRACKET[0], POLYAMINE_IGG_MULTIPLIER_BRACKET[1]):
        row = dose_at_multiplier(multiplier)
        reduction = baseline / row["total_nm"]
        rows.append(
            {
                "multiplier": multiplier,
                "free_nm": row["free_nm"],
                "total_nm": row["total_nm"],
                "dose_mg_per_kg": row["dose_mg_per_kg"],
                "dose_reduction": reduction,
                "benefit_absorbed_by_the_sink": multiplier / reduction,
            }
        )
    return tuple(rows)


def the_sink_absorbs_most_of_the_benefit() -> dict[str, object]:
    """The finding this module exists for, computed from report 153's own dose model."""
    rows = compression_table()
    floor_row, ceiling_row = rows[1], rows[2]
    return {
        "measured_permeability_gain": POLYAMINE_IGG_MULTIPLIER_BRACKET,
        "dose_reduction_delivered": (
            floor_row["dose_reduction"],
            ceiling_row["dose_reduction"],
        ),
        "benefit_absorbed_by_the_sink": (
            floor_row["benefit_absorbed_by_the_sink"],
            ceiling_row["benefit_absorbed_by_the_sink"],
        ),
        "why": (
            "the required total is free x (1 + sink/(free + IC50)); lowering free moves the system "
            "out of the regime where the sink is saturated and into the one where that amplifier "
            "is largest"
        ),
        "the_arm_is": "sink-limited, not barrier-limited",
        "prediction": (
            "engineering an anti-CD47 agent for better nervous-system penetration will not widen "
            "its therapeutic index, because the dose and the anemia are both set by erythrocyte "
            "CD47 and the modification does not touch it"
        ),
        "depends_on_report_153": (
            "the sink and the published anemia are one binding event; that identity is what caps "
            "the benefit"
        ),
    }


def the_low_free_amplifier() -> dict[str, float]:
    """The amplifier in the limit where free concentration is small against the IC50."""
    sink = erythrocyte_cd47_sink_nm(9.0e12, 5.0e4)
    return {
        "sink_nm": sink,
        "ic50_nm": CANINE_BLOCKADE_IC50_NM,
        "amplifier_as_free_goes_to_zero": 1.0 + sink / CANINE_BLOCKADE_IC50_NM,
        "amplifier_at_the_stored_coefficient": sink_amplification(
            plasma_required_at_penetration(stored_penetration_coefficient()), sink
        ),
    }


def minimum_penetration_that_clears_the_ceiling(
    *, tolerance: float = 1.0e-9
) -> float:
    """Bisect for the penetration coefficient at which the median corner meets the ceiling.

    Endpoints are checked before the loop rather than assumed, which is the guard report 153's
    ``required_compartment_rate`` was noted as lacking.
    """
    midpoint_count = math.sqrt(
        ERYTHROCYTE_COUNT_SWEEP_PER_L[0] * ERYTHROCYTE_COUNT_SWEEP_PER_L[1]
    )
    midpoint_copies = math.sqrt(
        CD47_COPIES_SWEEP_PER_CELL[0] * CD47_COPIES_SWEEP_PER_CELL[1]
    )
    weights = MOLECULAR_WEIGHT_BRACKET_KDA()
    midpoint_weight = math.sqrt(weights[0] * weights[1])
    # 100.0 ml/kg, not the geometric midpoint of the volume bracket, because the purpose of this
    # threshold is to explain why report 153's penetration sweep refused, and that sweep holds the
    # volume at 100.0. A different midpoint would give a threshold that explains nothing.
    midpoint_volume = REPORT_153_SWEEP_VOLUME_ML_PER_KG
    sink = erythrocyte_cd47_sink_nm(midpoint_count, midpoint_copies)

    def clears(penetration: float) -> bool:
        total = total_at_penetration(sink, penetration)
        dose = dose_required_mg_per_kg(total, midpoint_weight, midpoint_volume)
        return dose <= TOLERATED_DOSE_CEILING_MG_PER_KG

    lo, hi = 1.0e-8, PENETRATION_COEFFICIENT_CAP
    if clears(lo):
        raise ValueError("the low endpoint already clears the ceiling; the bracket is wrong")
    if not clears(hi):
        raise ValueError("the high endpoint does not clear the ceiling; the bracket is wrong")
    while hi - lo > tolerance:
        mid = math.sqrt(lo * hi)
        if clears(mid):
            hi = mid
        else:
            lo = mid
    return hi


def no_sweep_here_can_refuse() -> dict[str, object]:
    """Report 150's rule applied by this module against its own best result, and against itself.

    Under the measured multiplier the penetration bracket moves entirely above the refusal
    threshold, so it closes unanimously -- which means it measures the stipulated ceiling rather
    than the biology, exactly as report 153's volume and sink sweeps did.

    The clearance sweep was written here as the informative one and **is not**: at the 111-fold
    permeability floor even a hundredfold loss of plasma residence leaves the coefficient above the
    threshold, so :func:`sweep_clearance_penalty` returns ROBUSTLY_CLOSED too. The penalty that
    would refuse is computed below; reaching it would mean widening the bracket until the sweep
    became informative, which is the defect report 150 names. The bracket is left where the
    plausible range puts it and the sweep is declared uninformative instead.

    So this module contains **no informative sweep**. What is informative is the threshold and the
    margin over it, and the remaining gap is not a continuum at all: it is whether a modified
    construct still binds its antigen, which is a yes or no.
    """
    threshold = minimum_penetration_that_clears_the_ceiling()
    low = stored_penetration_coefficient() * POLYAMINE_IGG_MULTIPLIER_BRACKET[0]
    refusing_penalty = low / threshold
    return {
        "refusal_threshold": threshold,
        "stored_coefficient_margin": stored_penetration_coefficient() / threshold,
        "modified_bracket": (min(low, PENETRATION_COEFFICIENT_CAP), PENETRATION_COEFFICIENT_CAP),
        "modified_bracket_lies_entirely_above_the_threshold": low > threshold,
        "uninformative_sweeps": ("penetration coefficient under the multiplier", "sweep_clearance_penalty"),
        "why_uninformative": (
            "the ceiling they clear is a STIPULATED 30 mg/kg with no canine dose-limiting toxicity "
            "behind it, and neither bracket spans a refusal, so both measure that stipulation"
        ),
        "clearance_penalty_that_would_refuse": refusing_penalty,
        "why_the_bracket_was_not_widened_to_reach_it": (
            "a penalty of that size would take a two-week antibody half-life to about forty "
            "minutes; widening the bracket until the sweep became informative is the defect report "
            "150 names, so the bracket stays where the plausible range puts it"
        ),
        "informative_sweep_here": None,
        "what_is_informative_instead": (
            "the refusal threshold and the margin over it, and the fact that the remaining gap is "
            "binary rather than continuous: whether a polyamine-modified anti-CD47 Fc fusion still "
            "binds canine CD47"
        ),
        "rule_applied": "report 150: a bracket that could not have refused measures its own choice",
    }


def sweep_clearance_penalty(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep the unmeasured clearance cost of the modification. The informative sweep here."""
    from canine_onc.escape.robustness import sweep

    midpoint_count = math.sqrt(
        ERYTHROCYTE_COUNT_SWEEP_PER_L[0] * ERYTHROCYTE_COUNT_SWEEP_PER_L[1]
    )
    midpoint_copies = math.sqrt(
        CD47_COPIES_SWEEP_PER_CELL[0] * CD47_COPIES_SWEEP_PER_CELL[1]
    )
    weights = MOLECULAR_WEIGHT_BRACKET_KDA()
    midpoint_weight = math.sqrt(weights[0] * weights[1])
    midpoint_volume = REPORT_153_SWEEP_VOLUME_ML_PER_KG
    sink = erythrocyte_cd47_sink_nm(midpoint_count, midpoint_copies)

    def closes(clearance_penalty: float) -> bool:
        penetration = modified_penetration_coefficient(
            POLYAMINE_IGG_MULTIPLIER_BRACKET[0], clearance_penalty
        )
        total = total_at_penetration(sink, penetration)
        return (
            dose_required_mg_per_kg(total, midpoint_weight, midpoint_volume)
            <= TOLERATED_DOSE_CEILING_MG_PER_KG
        )

    lo, hi = CLEARANCE_PENALTY_SWEEP
    return sweep(
        "plasma clearance penalty of polyamine modification",
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            "the measured permeability floor of 111-fold, not the 349-fold ceiling",
            "a STIPULATED 30 mg/kg ceiling with no canine dose-limiting toxicity behind it",
            (
                "retention of antigen binding and FcRn binding after modification, neither of "
                "which was assayed in PMID 8627316"
            ),
        ),
    )


def penetration_monte_carlo(*, n: int = 20000, seed: int = 11) -> dict[str, float]:
    """Joint sample over the multiplier, the clearance penalty, and report 153's dose inputs."""
    import random

    rng = random.Random(seed)
    weights = MOLECULAR_WEIGHT_BRACKET_KDA()
    doses: list[float] = []
    for _ in range(n):
        multiplier = math.exp(
            rng.uniform(
                math.log(POLYAMINE_IGG_MULTIPLIER_BRACKET[0]),
                math.log(POLYAMINE_IGG_MULTIPLIER_BRACKET[1]),
            )
        )
        penalty = math.exp(
            rng.uniform(math.log(CLEARANCE_PENALTY_SWEEP[0]), math.log(CLEARANCE_PENALTY_SWEEP[1]))
        )
        count = rng.uniform(*ERYTHROCYTE_COUNT_SWEEP_PER_L)
        copies = rng.uniform(*CD47_COPIES_SWEEP_PER_CELL)
        weight = rng.uniform(*weights)
        volume = rng.uniform(*VOLUME_SWEEP_ML_PER_KG)
        penetration = modified_penetration_coefficient(multiplier, penalty)
        total = total_at_penetration(erythrocyte_cd47_sink_nm(count, copies), penetration)
        doses.append(dose_required_mg_per_kg(total, weight, volume))
    doses.sort()
    return {
        "n": float(n),
        "p05_dose_mg_per_kg": doses[int(0.05 * n)],
        "median_dose_mg_per_kg": doses[n // 2],
        "p95_dose_mg_per_kg": doses[int(0.95 * n)],
        "max_dose_mg_per_kg": doses[-1],
        "fraction_under_the_stipulated_ceiling": sum(
            1 for d in doses if d <= TOLERATED_DOSE_CEILING_MG_PER_KG
        )
        / n,
    }


def what_the_permeability_measurements_do_not_show() -> tuple[str, ...]:
    """Five things these two papers do not establish, each load-bearing."""
    return (
        (
            "No canine PS at either barrier, for any molecule. Both papers are rat, and invariant 2 "
            "forbids substituting them silently; the transfer is named on the claim."
        ),
        (
            "PMID 8627316 modified generic human IgG, not a blocking antibody. Nothing here shows a "
            "polyamine-modified CV1-hIgG4 still binds canine CD47."
        ),
        (
            "Covalent amine modification can destroy what the molecule is for. Antigen binding was "
            "not assayed, and this route's whole value is a blockade."
        ),
        (
            "FcRn binding -- what gives an antibody its long plasma half-life -- was not assayed "
            "either. PMID 8028478 reports that glycated proteins had significantly decreased plasma "
            "half-lives; whether polyamine modification does the same is unreported, which is why "
            "the clearance penalty is swept rather than assigned."
        ),
        (
            "The PS ratio is taken as a multiplier on a steady-state concentration ratio, which "
            "holds only if efflux from the compartment is unchanged by the modification. That is "
            "unmeasured and load-bearing."
        ),
    )


def decide_molecular_penetration() -> dict[str, object]:
    """Decide what this module settles and what it leaves. The route does not move."""
    refutation = the_nerve_is_not_leakier_than_the_brain()
    absorption = the_sink_absorbs_most_of_the_benefit()
    return {
        "hypothesis_verdict": refutation["verdict"],
        "the_import_was_not_a_scope_error": refutation[
            "nerve_value_lies_inside_the_brain_range"
        ],
        "penetration_is_a_design_variable": True,
        "measured_multiplier_on_igg": POLYAMINE_IGG_MULTIPLIER_BRACKET,
        "dose_reduction_delivered": absorption["dose_reduction_delivered"],
        "benefit_absorbed_by_the_sink": absorption["benefit_absorbed_by_the_sink"],
        "the_arm_is": absorption["the_arm_is"],
        "refusal_threshold": minimum_penetration_that_clears_the_ceiling(),
        "informative_sweep": None,
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "the_new_gap": (
            "retention of antigen binding and FcRn binding by a polyamine-modified anti-CD47 Fc "
            "fusion -- a named construct question, narrower than the coefficient it replaces"
        ),
    }


def molecular_penetration_claim() -> Claim:
    """The transfer, with both legs named and the modelling assumption stipulated."""
    return Claim(
        name="L6 lymphoma: penetration is a molecular property, and the sink caps its benefit",
        statement=(
            "The blood-nerve barrier is not leakier than the blood-brain barrier for an antibody "
            "(PMID 8202551: nerve IgG PS 0.079e-6 inside the brain range 0.028e-6 to 0.151e-6, same "
            "animals, same method), so this arm's CNS-derived penetration coefficient is not a "
            "scope error. Penetration is instead a property of the molecule: insulin crosses the "
            "blood-nerve barrier 329-fold faster than albumin by receptor-mediated transport, and "
            "putrescine modification raises the PS of IgG itself 111- to 349-fold at nerve and "
            "brain (PMID 8627316). Applied to report 153's dose model that measured gain delivers "
            "only a 2.75- to 4.79-fold dose reduction, because the required total is "
            "free x (1 + sink/(free + IC50)) and 40- to 73-fold of the benefit is absorbed by the "
            "erythrocyte CD47 sink. The arm is sink-limited, not barrier-limited. The route does "
            "not move."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID 8202551; PMID 8627316; PMID 8028478",
            note=(
                "Both permeability papers are normal adult rat. The modified molecule is generic "
                "human IgG, not a CD47-blocking agent, and neither antigen binding nor FcRn "
                "binding was assayed after modification. The PS ratio is used as a multiplier on a "
                "steady-state concentration ratio, which assumes efflux from the compartment is "
                "unchanged. No rate is assigned and no route moves."
            ),
            transfer_direction=(
                "rat blood-nerve barrier PS for generic IgG -> canine endoneurial penetration of a "
                "CD47-blocking Fc fusion; and PS influx clearance -> steady-state concentration "
                "ratio"
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "a 30 mg/kg tolerated-dose ceiling, stipulated by report 153 with no canine "
                    "dose-limiting toxicity behind it"
                ),
                "a clearance penalty swept over 1 to 100 rather than measured",
                "efflux from the compartment unchanged by the modification",
                "retention of antigen binding and FcRn binding after polyamine conjugation",
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "penetration", "sink", "negative-result"),
    )
