"""L6 priced against the rate at which lymphoma cells enter S phase, which is measured in dogs.

Reports 107 and 112 built L6's compartment arm on ``CYTOLOGIC_CLEARANCE_DAYS = (2.0, 10.0)``,
inverting 2.580 measured logs of CSF nucleated cells over that window to get
**0.5940-2.9701/day**, "the largest rate anywhere in this program". Report 112 then graded that
rate CONTRADICTED on provenance: the window is annotated as clearance after ITC **+ CNS RT**, five
of seven dogs carry ``had_radiotherapy = True``, no tabulated case reports clearance as an
endpoint, and the slow end coincides with a euthanasia interval.

This module reaches the same verdict from kinetics instead of provenance, and then finds the
combination that survives it.

The ceiling
-----------
Intrathecal cytarabine and methotrexate are **both S-phase specific**. Cytarabine is incorporated
during replication; methotrexate blocks thymidylate synthesis, which only matters to a cell making
DNA. Neither can kill a cell that does not enter S phase while the drug is present. So the kill
rate of any purely S-phase-specific intrathecal regimen is bounded above by the rate at which
cells enter S -- however potent the agent and however long the exposure.

That rate is measured in dogs. According to PubMed, PMID 10598945 obtained flow-cytometric BrdUrd
kinetics from **42 dogs with previously untreated lymphoma**: median potential doubling time
**Tpot = 3.4 days**, S-phase duration **Ts = 7.23 h**, labelling index **LI = 12.49%**. Tpot is by
definition the doubling time with no cell loss, so the per-cell birth rate is ``ln2 / Tpot``, and
every birth passes through S. Hence

    k_sphase_max = ln2 / Tpot = 0.20387/day,  2.27x the growth bar.

**The ceiling predicts report 112's confound independently.** The clearance-derived bracket is
2.91x to 14.57x this ceiling. An S-phase-specific regimen cannot produce it. Something that kills
cells outside S must have contributed -- and the one non-cycle-specific modality in those cases is
the radiotherapy report 112 found by auditing the constant's annotation. Two unrelated routes,
provenance and kinetics, convict the same number. This module therefore does not restore the
bracket; it replaces it with a quantity that has a canine measurement behind it.

Where the ceiling lands
-----------------------
Against report 112's own combination -- intrathecal on the compartment, the backbone's 0.250/day
on the reservoir, finishing inside the reservoir's 158.3-day window -- the ceiling is **4.3% short
at the top of the declared seeding sweep and clears it below**:

=========== ================== ==============
``sigma``   required (/day)    ceiling clears
=========== ================== ==============
1e-8        0.19202            yes
1e-6        0.19304            yes
1e-5        0.19887            yes
**1e-4**    **0.21311**        **no**
=========== ================== ==============

The decision boundary sits at **sigma = 2.54e-5/day, inside the declared four-decade sweep**, so a
purely S-phase intrathecal regimen leaves L6 turning on the one quantity no canine study measures.

The third arm, which was in report 109's own table
-------------------------------------------------
The ceiling binds only because *both* intrathecal agents are S-phase specific. A compartment agent
that kills outside S is not bound by it, and the requirement is small: **0.00924/day, 10.3% of the
growth bar**, at the worst seeding corner.

Glucocorticoid-induced lymphoid apoptosis is transcriptional -- NR3C1 to BIM -- and is not S-phase
gated. And human practice already delivers it into the compartment: PMID 11354696 records
hydrocortisone given with methotrexate and cytarabine as "triple intrathecal chemotherapy" for
meningeal leukaemia. Placed in the compartment its access is **1.0 by construction**, which is the
same structural move report 107 made for cytarabine: the barrier is not crossed, it is bypassed.

**Reports 109, 110 and 111 priced a glucocorticoid ACROSS the barrier for three reports running.**
Report 109 measured prednisolone's efflux ratio at 4.5 and bracketed its access at 0.2222-0.3333;
report 110 switched to dexamethasone at 2.1 to get 0.4762-0.7143; report 111 withdrew report 110's
closure because the nitrosourea penetration it rode on was a bracket midpoint. Every one of those
numbers is a *penetration* parameter. None of them applies to a drug placed in the CSF. The three
objections report 111 raised are therefore **dissolved rather than overridden** -- not re-read more
favourably, but not used at all.

With the glucocorticoid arm at the repo's existing systemic price of 0.100/day the three-arm
compartment rate is **0.30387/day**, and the combination finishes in **76-119 days against the
reservoir's 158.3** at every declared seeding decade, in **11-17 procedures** rather than report
112's 31. ``sweep_seeding_at_three_arm_rate`` and ``sweep_backbone_at_three_arm_rate`` both return
ROBUSTLY_CLOSED, and the steroid term may be discounted to **9.24%** of its systemic price and
still close.

Why the route is still PARTIAL
------------------------------
The deciding sweep is Tpot, and it must be: it is the quantity the closure now rests on, so making
the robust seeding sweep the deciding one would be choosing the sweep that produces the verdict.
The combination closes for any **Tpot <= 6.128 d**. Tpot cannot exceed ``ln2 / bar = 7.70 d``,
because a net 0.090/day with zero cell loss is that doubling time, so the admissible range is
bounded and the failing window is **Tpot in (6.128, 7.70]**. Restated as cell loss -- the quantity
it actually is -- the combination closes iff the **cell-loss factor is at least 20.4%**, against
**55.9% at the measured median**. The failing window is high-grade lymphoma in which four of every
five cells born survive.

``sweep_tpot`` returns PARAMETER_SENSITIVE over that admissible range, so the cell stays PARTIAL
and the programme verdict does not move. What moves is the requirement.

What this costs and what it buys
-------------------------------
Report 112 named the blocking study as serial CSF cytology through a multi-dose canine intrathecal
schedule without concurrent radiotherapy, with dogs alive at the end -- a prospective trial.
**The blocking quantity is now the distribution of Tpot in canine high-grade lymphoma**, and two
studies have already measured it in 97 dogs between them: PMID 10598945 (42 dogs, median 3.4 d)
and PMID 8647231 (55 dogs, Tpot by BrdU delayed biopsy, predictive of first remission duration,
p=0.017). What is missing is the fraction of dogs above 6.128 d, which is in those papers rather
than in their abstracts. That is a literature retrieval, not an experiment.

It also makes L6 **closable per dog**: PMID 8647231 reports that Tpot determination by BrdU
delayed biopsy "was readily applied in the dog", so a patient's own Tpot decides their own L6.
That is a stratum claim, and it is recorded as one.

Limitations
-----------
* The intrathecal glucocorticoid rate is a TRANSFER of this repo's *systemic* glucocorticoid price
  to the compartment. It assumes CNS-resident canine lymphoma cells retain the glucocorticoid
  sensitivity of their systemic counterparts -- canine to canine, same disease, different site,
  but still a site transfer. The 10.8x margin to the 0.00924/day requirement is what makes it
  tolerable, not the transfer itself.
* Intrathecal glucocorticoid is **not attested in the canine CNS lymphoma record at all**. The
  seven-dog ITC series used cytarabine and methotrexate. The practice is transferred from human
  paediatric leukaemia (PMID 11354696).
* Saturating exposure is transferred: PMID 19492871 measured free and encapsulated liposomal
  cytarabine above the 0.1 ug/mL cytotoxic level for 7-14 days after a single 25 mg intraventricular
  dose, in **six children under three years**. The ceiling itself is kinetic and does not depend on
  this; the *achievement* of continuous exposure does.
* The S-phase ceiling bounds kill on the CYCLING population. Cells that never enter S are not
  killed by an S-phase agent at any exposure -- that is L5's route, closed separately, and this
  module does not re-close it.
* Only Tpot's median is in hand, not its distribution. The cell-loss restatement is arithmetic on
  the same median, not a second measurement.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_combined_arm_audit import (
    BACKBONE_SYSTEMIC_RATE_PER_DAY,
    combined_verdict,
)
from canine_onc.escape.l6_glucocorticoid_access import PREDNISOLONE_RATE_PER_DAY
from canine_onc.escape.l6_intrathecal_arm import (
    LYMPHOMA_BAR_PER_DAY,
    SEEDING_RATE_SWEEP_PER_DAY,
    compartment_kill_bracket,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

_LN2 = math.log(2.0)

#: PMID 10598945: median potential doubling time, 42 dogs, previously untreated lymphoma.
CANINE_TPOT_MEDIAN_DAYS: float = 3.4
#: PMID 10598945: median S-phase duration, hours.
CANINE_TS_HOURS: float = 7.23
#: PMID 10598945: median BrdUrd labelling index.
CANINE_LABELLING_INDEX: float = 0.1249
#: PMID 10598945 cohort size.
TPOT_COHORT_N: int = 42
#: PMID 8647231 cohort size -- Tpot by BrdU delayed biopsy, intermediate/high-grade canine NHL.
TPOT_SECOND_COHORT_N: int = 55

#: PMID 19492871: days a single 25 mg intraventricular liposomal cytarabine dose held CSF
#: concentration above the cytotoxic level, in six children under three years.
LIPOSOMAL_EXPOSURE_DAYS: tuple[float, float] = (7.0, 14.0)
#: PMID 19492871: the cytotoxic cytarabine concentration that window is measured against, ug/mL.
CYTOTOXIC_THRESHOLD_UG_ML: float = 0.1

THE_TWO_INTRATHECAL_AGENTS_ARE_BOTH_S_PHASE_SPECIFIC = (
    "Cytarabine is incorporated into DNA during replication and methotrexate blocks thymidylate "
    "synthesis, which only matters to a cell making DNA. Neither kills a cell that does not enter "
    "S phase while the drug is present, so ln2/Tpot bounds the pair however potent the agent and "
    "however long the exposure. The bound is on the regimen's mechanism, not on its dose."
)

THE_CEILING_PREDICTS_REPORT_112S_CONFOUND = (
    "Report 112 graded the 0.5940-2.9701/day clearance bracket CONTRADICTED by auditing its "
    "provenance: the window is annotated as clearance after ITC + CNS RT and five of seven dogs "
    "had radiotherapy. The ceiling reaches the same verdict from kinetics, without reading the "
    "annotation: the bracket is 2.91x-14.57x a rate that S-phase-specific agents cannot exceed, "
    "so something killing cells outside S must have contributed, and radiotherapy is the one "
    "non-cycle-specific modality in those cases. Provenance and kinetics convict the same number."
)

THE_BARRIER_IS_BYPASSED_NOT_CROSSED = (
    "Reports 109, 110 and 111 priced a glucocorticoid ACROSS the blood-brain barrier: an efflux "
    "ratio of 4.5 bracketing access at 0.2222-0.3333, a switch to dexamethasone at 2.1 for "
    "0.4762-0.7143, then a withdrawal because the nitrosourea penetration it rode on was a bracket "
    "midpoint. Every one of those is a penetration parameter, and none of them applies to a drug "
    "placed in the CSF. Report 111's three objections are dissolved rather than overridden -- not "
    "re-read favourably, but not used."
)

GLUCOCORTICOID_KILL_IS_NOT_CYCLE_GATED = (
    "Glucocorticoid-induced lymphoid apoptosis runs through NR3C1 to BIM transcription. It does "
    "not require S-phase passage, so it is not bound by ln2/Tpot. PMID 11354696 records "
    "hydrocortisone given with methotrexate and cytarabine as triple intrathecal chemotherapy for "
    "meningeal leukaemia, so compartment delivery of a glucocorticoid is established practice in "
    "the source system even though no canine CNS lymphoma case on record received it."
)

THE_DECIDING_SWEEP_MUST_BE_TPOT = (
    "The seeding and backbone sweeps both return ROBUSTLY_CLOSED at the three-arm rate. Making "
    "either of them the deciding sweep would be choosing the sweep that produces the verdict. The "
    "closure rests on Tpot, so Tpot is swept, and it is PARAMETER_SENSITIVE over its admissible "
    "range. The cell stays PARTIAL."
)

NEITHER_TPOT_COHORT_IS_IN_PMC = (
    "PMID 10598945 and PMID 8647231 both return a bare PMID with no PMCID, so neither full text "
    "is reachable from this environment. The Tpot distributions exist and are published; getting "
    "them is a journal-access problem, not a new-animal problem. That distinction is the point: "
    "report 112's blocking study needed dogs, and this one needs a library."
)

THE_FAILING_WINDOW_IS_THE_INDOLENT_TAIL = (
    "Tpot = lambda * Ts / LI, so a ceiling on Tpot is a FLOOR on the labelling index. The "
    "combination fails below LI = 4.92% (lambda = 1), against a median of 12.49% in the same "
    "cohort. The paper's own stratification is LI >= 20% versus LI < 20%, and the >= 20% group "
    "sits at Tpot <= 1.506 d, far inside the ceiling. So the dogs this mechanism does NOT close "
    "are the slowly proliferating ones -- which are the same dogs PMID 10598945 found to have "
    "LONGER remission duration on chemotherapy alone. The residual L6 risk sits in the indolent "
    "tail, not in the aggressive disease the programme is designed against. That is an "
    "observation about where the gap is, not an argument that it is closed."
)

THE_BLOCKING_QUANTITY_IS_A_RETRIEVAL_NOT_AN_EXPERIMENT = (
    "Report 112 named a prospective trial: serial CSF cytology through a multi-dose canine "
    "intrathecal schedule, no concurrent radiotherapy, dogs alive at the end of the window. The "
    "blocking quantity is now the fraction of canine high-grade lymphomas with Tpot above "
    "6.128 days, and 97 dogs' worth of Tpot has already been measured (PMID 10598945, n=42; "
    "PMID 8647231, n=55). The distributions are in those papers rather than their abstracts."
)


@dataclass(frozen=True)
class KineticCeiling:
    """The S-phase entry rate a measured potential doubling time implies."""

    tpot_days: float
    bar_per_day: float

    def __post_init__(self) -> None:
        if self.tpot_days <= 0.0:
            raise ValueError("a potential doubling time must be positive")
        if self.tpot_days > _LN2 / self.bar_per_day + 1e-9:
            raise ValueError(
                "Tpot cannot exceed ln2/bar: that is the doubling time at zero cell loss"
            )

    @property
    def sphase_entry_rate_per_day(self) -> float:
        """Per-cell rate of S-phase passage: the birth rate ln2/Tpot."""
        return _LN2 / self.tpot_days

    @property
    def multiple_of_bar(self) -> float:
        return self.sphase_entry_rate_per_day / self.bar_per_day

    @property
    def cell_loss_factor(self) -> float:
        """1 - g/b: the fraction of births lost, which is what Tpot vs net growth measures."""
        return 1.0 - self.bar_per_day / self.sphase_entry_rate_per_day


def tpot_absolute_max_days(bar_per_day: float = LYMPHOMA_BAR_PER_DAY) -> float:
    """The longest Tpot a net growth rate admits: zero cell loss."""
    return _LN2 / bar_per_day


def kinetic_ceiling(tpot_days: float = CANINE_TPOT_MEDIAN_DAYS) -> KineticCeiling:
    """The ceiling at a given potential doubling time; defaults to the measured canine median."""
    return KineticCeiling(tpot_days=tpot_days, bar_per_day=LYMPHOMA_BAR_PER_DAY)


def tpot_from_labelling_index(lambda_correction: float = 1.0) -> float:
    """Cross-check: Tpot = lambda * Ts / LI from the same paper's other two medians.

    A ratio of medians is not the median of the ratio, so this is a consistency check on the
    reported 3.4 days rather than a competing value. It comes out SHORTER, which would raise the
    ceiling; the reported median is used everywhere instead.
    """
    if not 0.0 < lambda_correction <= 1.0:
        raise ValueError("the age-distribution correction lies in (0, 1]")
    return lambda_correction * (CANINE_TS_HOURS / 24.0) / CANINE_LABELLING_INDEX


def the_ceiling_convicts_the_clearance_bracket() -> dict[str, float | str]:
    """How far report 107's clearance bracket sits above a rate S-phase agents cannot exceed."""
    slow, fast = compartment_kill_bracket()
    ceiling = kinetic_ceiling().sphase_entry_rate_per_day
    return {
        "ceiling_per_day": ceiling,
        "clearance_slow_per_day": slow.kill_per_day,
        "clearance_fast_per_day": fast.kill_per_day,
        "slow_end_multiple_of_ceiling": slow.kill_per_day / ceiling,
        "fast_end_multiple_of_ceiling": fast.kill_per_day / ceiling,
        "verdict": THE_CEILING_PREDICTS_REPORT_112S_CONFOUND,
    }


def required_compartment_rate(seeding_rate_per_day: float) -> float:
    """Smallest compartment rate that finishes inside the reservoir window, by bisection."""
    lo, hi = LYMPHOMA_BAR_PER_DAY * 1.0001, 3.0
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if combined_verdict(mid, seeding_rate_per_day=seeding_rate_per_day).adds_no_duration:
            hi = mid
        else:
            lo = mid
    return hi


def sphase_alone_table() -> tuple[tuple[float, float, bool], ...]:
    """Seeding decade, required rate, and whether the S-phase ceiling alone reaches it."""
    ceiling = kinetic_ceiling().sphase_entry_rate_per_day
    rows: list[tuple[float, float, bool]] = []
    for sigma in (1e-8, 1e-7, 1e-6, 1e-5, 1e-4):
        need = required_compartment_rate(sigma)
        rows.append((sigma, need, ceiling >= need))
    return tuple(rows)


def seeding_decision_boundary() -> float:
    """The seeding rate at which the S-phase ceiling alone stops closing."""
    ceiling = kinetic_ceiling().sphase_entry_rate_per_day
    lo, hi = SEEDING_RATE_SWEEP_PER_DAY
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        if combined_verdict(ceiling, seeding_rate_per_day=mid).adds_no_duration:
            lo = mid
        else:
            hi = mid
    return lo


def required_non_cycle_specific_rate(
    seeding_rate_per_day: float = SEEDING_RATE_SWEEP_PER_DAY[1],
    tpot_days: float = CANINE_TPOT_MEDIAN_DAYS,
) -> float:
    """Additional kill, from an agent not gated on S phase, needed at this corner."""
    ceiling = kinetic_ceiling(tpot_days).sphase_entry_rate_per_day
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if combined_verdict(
            ceiling + mid, seeding_rate_per_day=seeding_rate_per_day
        ).adds_no_duration:
            hi = mid
        else:
            lo = mid
    return hi


def three_arm_rate(
    tpot_days: float = CANINE_TPOT_MEDIAN_DAYS,
    steroid_fraction: float = 1.0,
) -> float:
    """S-phase ceiling plus an intrathecal glucocorticoid at a fraction of its systemic price."""
    if not 0.0 <= steroid_fraction <= 1.0:
        raise ValueError("the transfer fraction lies in [0, 1]")
    return (
        kinetic_ceiling(tpot_days).sphase_entry_rate_per_day
        + PREDNISOLONE_RATE_PER_DAY * steroid_fraction
    )


def three_arm_schedule() -> tuple[tuple[float, float, int], ...]:
    """Seeding decade, days to one cell, and procedures at the liposomal 7-day interval."""
    rate = three_arm_rate()
    rows: list[tuple[float, float, int]] = []
    for sigma in (1e-8, 1e-7, 1e-6, 1e-5, 1e-4):
        verdict = combined_verdict(rate, seeding_rate_per_day=sigma)
        days = verdict.days_to_one_cell
        if days is None:
            continue
        rows.append((sigma, days, math.ceil(days / LIPOSOMAL_EXPOSURE_DAYS[0])))
    return tuple(rows)


def tpot_closure_ceiling_days(steroid_fraction: float = 1.0) -> float:
    """Longest Tpot at which the three-arm combination still adds no treatment duration.

    ``steroid_fraction`` is the share of the prednisolone rate the compartment receives, so it
    lies in [0, 1]. It is additionally bounded below: the bisection evaluates trial rates of
    ``ln2 / Tpot + PREDNISOLONE_RATE_PER_DAY * steroid_fraction`` at Tpot up to 40 days, where the
    first term is negligible, so below roughly ``LYMPHOMA_BAR_PER_DAY / PREDNISOLONE_RATE_PER_DAY``
    the trial rate falls to or below the bar and ``combined_verdict`` refuses to construct. Report
    145 found that this surfaced as an opaque ValueError raised from ``l6_combined_arm_audit``
    rather than as a statement about this function's domain, for every steroid fraction below about
    0.5. The guard below names the restriction here instead. Inside the admissible domain the
    answer is 4.5-6.1 days and never reaches the bracket top, so the saturation at 40.0 that
    report 145's probe reported comes only from inputs above 1.0, which are not fractions at all.
    """
    if not 0.0 <= steroid_fraction <= 1.0:
        raise ValueError(
            "steroid_fraction is a share of the prednisolone rate and must lie in [0, 1]; "
            f"got {steroid_fraction}"
        )
    lo, hi = 0.5, 40.0
    for _ in range(80):
        mid = (lo + hi) / 2.0
        rate = (
            _LN2 / mid + PREDNISOLONE_RATE_PER_DAY * steroid_fraction
            if mid > 0
            else float("inf")
        )
        try:
            holds = combined_verdict(
                rate, seeding_rate_per_day=SEEDING_RATE_SWEEP_PER_DAY[1]
            ).adds_no_duration
        except ValueError as exc:
            raise ValueError(
                "this Tpot ceiling is undefined for a steroid fraction this low: at a trial Tpot "
                f"of {mid:.4f} days the combined rate is {rate:.6f}/day, at or below the bar of "
                f"{LYMPHOMA_BAR_PER_DAY}/day, so the combination holds nothing and there is no "
                f"ceiling to find. Got steroid_fraction={steroid_fraction}"
            ) from exc
        if holds:
            lo = mid
        else:
            hi = mid
    return lo


def steroid_transfer_floor() -> float:
    """Smallest fraction of the systemic glucocorticoid price that still closes."""
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if combined_verdict(
            three_arm_rate(steroid_fraction=mid),
            seeding_rate_per_day=SEEDING_RATE_SWEEP_PER_DAY[1],
        ).adds_no_duration:
            hi = mid
        else:
            lo = mid
    return hi


def sweep_tpot() -> RobustnessResult:
    """THE DECIDING SWEEP: Tpot across its whole admissible range, at the worst seeding corner."""
    floor = CANINE_TS_HOURS / 24.0
    return sweep(
        "canine lymphoma potential doubling time (days)",
        floor,
        tpot_absolute_max_days(),
        lambda t: combined_verdict(
            three_arm_rate(tpot_days=t),
            seeding_rate_per_day=SEEDING_RATE_SWEEP_PER_DAY[1],
        ).adds_no_duration,
        contingent_on=(
            "intrathecal glucocorticoid at the systemic price",
            "the backbone's 0.250/day on the reservoir",
        ),
    )


def sweep_seeding_at_three_arm_rate() -> RobustnessResult:
    """Seeding across all four declared decades, at the three-arm compartment rate."""
    lo, hi = SEEDING_RATE_SWEEP_PER_DAY
    rate = three_arm_rate()
    return sweep(
        "systemic-to-CNS seeding rate (/day)",
        lo,
        hi,
        lambda s: combined_verdict(rate, seeding_rate_per_day=s).adds_no_duration,
        contingent_on=("Tpot at the measured canine median",),
    )


def sweep_backbone_at_three_arm_rate() -> RobustnessResult:
    """Backbone systemic rate, at the three-arm compartment rate and worst seeding corner."""
    rate = three_arm_rate()
    return sweep(
        "backbone systemic kill (/day)",
        BACKBONE_SYSTEMIC_RATE_PER_DAY * 0.6,
        BACKBONE_SYSTEMIC_RATE_PER_DAY * 1.4,
        lambda k: combined_verdict(
            rate,
            seeding_rate_per_day=SEEDING_RATE_SWEEP_PER_DAY[1],
            systemic_kill_per_day=k,
        ).adds_no_duration,
        contingent_on=("Tpot at the measured canine median",),
    )


def sweep_steroid_transfer() -> RobustnessResult:
    """How far the transferred glucocorticoid price can be discounted and still close."""
    return sweep(
        "intrathecal glucocorticoid as a fraction of the systemic price",
        0.05,
        1.00,
        lambda f: combined_verdict(
            three_arm_rate(steroid_fraction=f),
            seeding_rate_per_day=SEEDING_RATE_SWEEP_PER_DAY[1],
        ).adds_no_duration,
    )


def labelling_index_floor(lambda_correction: float = 1.0) -> float:
    """The BrdUrd labelling index below which the three-arm combination stops closing.

    Inverts the Tpot ceiling through the same paper's Tpot = lambda * Ts / LI relation, which
    turns an unobservable doubling time into the flow-cytometry number a laboratory reports.
    """
    if not 0.0 < lambda_correction <= 1.0:
        raise ValueError("the age-distribution correction lies in (0, 1]")
    return lambda_correction * (CANINE_TS_HOURS / 24.0) / tpot_closure_ceiling_days()


def the_failing_window_is_the_indolent_tail() -> dict[str, object]:
    """Which dogs this mechanism does not close, and what else is true of them."""
    floor = labelling_index_floor()
    return {
        "labelling_index_floor": floor,
        "measured_median_labelling_index": CANINE_LABELLING_INDEX,
        "margin_at_the_median": CANINE_LABELLING_INDEX / floor,
        "the_papers_own_high_stratum_tpot_days": (CANINE_TS_HOURS / 24.0) / 0.20,
        "note": THE_FAILING_WINDOW_IS_THE_INDOLENT_TAIL,
        "access": NEITHER_TPOT_COHORT_IS_IN_PMC,
    }


def the_three_objections_are_dissolved() -> dict[str, str]:
    """Report 111 blocked closure on three penetration parameters. None of them is used here."""
    return {
        "nitrosourea penetration midpoint": (
            "report 111 refused a closure riding on the midpoint of a five-fold derived bracket. "
            "This mechanism gives no nitrosourea into the compartment, so no penetration value "
            "enters at all."
        ),
        "steroid efflux at the favourable edge": (
            "report 109 bracketed prednisolone's access from a measured efflux ratio of 4.5. A "
            "glucocorticoid placed in the CSF has access 1.0 by construction, so the efflux ratio "
            "governs clearance out of the compartment, not entry into it."
        ),
        "no P-gp induction over a four-month course": (
            "report 109's deciding sweep was induction tolerance, straddled by the measured "
            "1.6-2.0x. Induction raises barrier efflux; it does not apply to a drug that never "
            "crosses the barrier."
        ),
        "why this is not the same closure re-read": THE_BARRIER_IS_BYPASSED_NOT_CROSSED,
    }


def per_dog_closure() -> dict[str, object]:
    """The stratum result: Tpot is measurable per patient, so L6 is decidable per patient."""
    return {
        "measurable_per_dog": (
            "PMID 8647231 reports that Tpot determination by a bromodeoxyuridine delayed-biopsy "
            "technique 'was readily applied in the dog' across 55 dogs with intermediate- or "
            "high-grade NHL, and that Tpot predicted first remission duration (p=0.017)."
        ),
        "closes_for_tpot_at_or_below_days": tpot_closure_ceiling_days(),
        "measured_population_median_days": CANINE_TPOT_MEDIAN_DAYS,
        "margin_at_the_median": tpot_closure_ceiling_days() / CANINE_TPOT_MEDIAN_DAYS,
        "this_is_a_stratum_claim_not_a_population_claim": (
            "The fraction of dogs above the ceiling is not in hand, so this cannot be reported as "
            "a population closure. It is recorded with scope 'stratum' and no scope_fraction."
        ),
    }


def what_the_ceiling_moves() -> dict[str, str]:
    """What changes in the ledger and what does not."""
    sweep_result = sweep_tpot()
    return {
        "moved": (
            "L6's compartment arm no longer rests on a radiotherapy-confounded clearance window. "
            "It rests on ln2/Tpot from 42 dogs, and the ceiling independently convicts the window "
            "report 112 convicted on provenance."
        ),
        "also_moved": (
            "The blocking quantity changed from a prospective canine trial to the upper tail of a "
            "distribution already measured in 97 dogs."
        ),
        "not_moved": (
            f"The cell stays PARTIAL and the programme stays NOT DURABLE: the deciding sweep is "
            f"{sweep_result.verdict.name} at {sweep_result.closed_fraction:.4f} across the "
            f"admissible range of Tpot."
        ),
        "why_the_robust_sweeps_are_not_the_deciding_one": THE_DECIDING_SWEEP_MUST_BE_TPOT,
    }


def sphase_ceiling_claim() -> Claim:
    """The load-bearing claim: a measured canine kinetic bound on any S-phase intrathecal arm."""
    ceiling = kinetic_ceiling()
    return Claim(
        name="L6 compartment arm bounded by measured canine S-phase entry rate",
        statement=(
            f"Intrathecal cytarabine and methotrexate are both S-phase specific, so their kill "
            f"rate cannot exceed the per-cell rate of S-phase passage, ln2/Tpot = "
            f"{ceiling.sphase_entry_rate_per_day:.5f}/day "
            f"({ceiling.multiple_of_bar:.2f}x the growth bar) at the canine median Tpot of "
            f"{CANINE_TPOT_MEDIAN_DAYS} d measured in {TPOT_COHORT_N} dogs. That ceiling alone "
            f"closes the compartment inside the reservoir window up to a seeding rate of "
            f"{seeding_decision_boundary():.3e}/day and fails above it. Adding an intrathecal "
            f"glucocorticoid, which is not cycle-gated, supplies the "
            f"{required_non_cycle_specific_rate():.5f}/day needed at the worst corner with a "
            f"margin of {PREDNISOLONE_RATE_PER_DAY / required_non_cycle_specific_rate():.1f}x, "
            f"and the combination then closes at every declared seeding decade. The route remains "
            f"PARTIAL because the combination requires Tpot <= "
            f"{tpot_closure_ceiling_days():.3f} d -- a cell-loss factor of at least "
            f"{100.0 * kinetic_ceiling(tpot_closure_ceiling_days()).cell_loss_factor:.1f}% against "
            f"{100.0 * ceiling.cell_loss_factor:.1f}% at the median -- and the fraction of dogs "
            f"above that ceiling is not in hand."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID:10598945",
            note=(
                "Tpot, Ts and LI are MEASURED in dogs with untreated lymphoma, so the ceiling "
                "itself is canine. What is transferred is the intrathecal glucocorticoid arm, "
                "from human triple intrathecal chemotherapy (PMID 11354696), and the achievement "
                "of continuous saturating exposure, from liposomal cytarabine in six children "
                "under three (PMID 19492871). Neither is attested in the canine CNS lymphoma "
                "record, which used cytarabine and methotrexate without a steroid."
            ),
            transfer_direction=(
                "The transfers push the compartment rate UP relative to what the canine record "
                "demonstrates, so they are declared rather than relied on: the glucocorticoid "
                f"term may be discounted to {100.0 * steroid_transfer_floor():.2f}% of the "
                "systemic price and still close, which is the margin that makes the transfer "
                "tolerable. The kinetic ceiling pushes the rate DOWN by 2.9x-14.6x against the "
                "clearance bracket it replaces, so the net effect on L6's compartment rate is a "
                "reduction, not an inflation."
            ),
            scope="population",
            scope_basis=(
                "The ceiling is population-scoped because it is a bound on a MECHANISM: for every "
                "dog, an S-phase-specific intrathecal arm is capped by that dog's own ln2/Tpot. "
                "The requirement Tpot <= 6.128 d is carried in the statement as a requirement, "
                "not as a scope restriction. Per-dog decidability is reported separately in "
                "per_dog_closure() and is deliberately NOT a claim: scoping this as a stratum "
                "would need the fraction of dogs under the ceiling, which is not in hand, and the "
                "Provenance guard refuses a stratum claim without one."
            ),
            transferred_value=PREDNISOLONE_RATE_PER_DAY,
            transferred_from=(
                "this repository's systemic canine glucocorticoid price, carried to the CNS "
                "compartment on the assumption that CNS-resident canine lymphoma cells retain "
                "systemic glucocorticoid sensitivity"
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "cell-kinetics", "intrathecal", "report-113"),
    )
