"""Report 194. The composition rescues report 141's operator, and the dose cap takes it back.

Report 193 priced the disseminated stratum against ``(1 - p)**n * burden < 1``, the criterion
:func:`canine_onc.escape.l6_target_marking_term.required_per_fraction_marking_probability`
implements. **That criterion was already superseded by report 141**, whose own docstring rejects
it in terms:

    A first pass at this treats a marked cell as a dead cell and asks only how many cycles leave
    no cell unmarked ... That conflates two steps. A marked cell is *cleared by the effector at a
    finite rate*, and the population *grows throughout*.

So report 193's headline -- that the obstruction is a per-fraction marking probability needing
0.975 -- is computed on the wrong requirement. Report 193's two factual findings stand and are
load-bearing here: the endpoint-class defect in the total-body budget, and the corrected budget of
9.2-10 Gy. Its framing does not. This module redoes the arithmetic on report 141's operator

    N -> N * [ (1 - p) + p * exp(-r * dt) ] * exp(g * dt)

and the answer is different in both directions at once.

**The composition rescues the operator.** Report 141's central refusal was that at a weekly
interval and the floor effector rate the multiplier is **1.0449** -- above one, so the population
grows and repetition cannot help. Report 141 priced a single node at report 137's floor of about
0.49. With report 192's composition of the radiation floor and report 190's measured ultrasound
node at the widest overlap, ``p`` rises to 0.8187 and the weekly multiplier falls to **0.4926**
independent, **0.5895** at worst correlation. The weekly schedule shrinks. That is a real reversal
of report 141's finding, produced by the combination the standing instruction asks for.

**And report 193's dose cap takes it back.** The composition needs the radiation node, and
radiation is the one node with an integral-dose budget: 4 fractions at 9.2 Gy, 5 at 10 Gy. The
schedule is therefore forced into two phases, and :func:`two_phase_schedule` prices both. Phase one
removes 1.4 to 2.3 logs. Phase two carries the ultrasound node alone at its measured 0.24, whose
multiplier at the **floor** effector rate is above one at every interval -- 1.0203 daily, 1.4716
weekly. The compartment regrows. Report 120's least-accessible rule makes the floor rate binding,
so the honest reading is: **the compartment shrinks while the dose budget lasts and then recovers.**

What the route needs, stated as a number
----------------------------------------
Not 0.975. Solving ``[(1-p) + p*exp(-r*dt)] * exp(g*dt) = 1`` at the floor effector rate gives the
marked fraction an **uncapped** node must exceed to hold the compartment on its own:

    dt = 1 d  ->  p > 0.3059        dt = 3 d  ->  p > 0.3763
    dt = 2 d  ->  p > 0.3407        dt = 7 d  ->  p > 0.5188

The measured ultrasound node is 0.24. The gap at a daily interval is **1.27-fold** -- the smallest
shortfall recorded anywhere in this eighty-four-report sequence, and three-fold smaller than report
193 believed. :func:`uncapped_node_threshold` derives it; nothing here is asserted.

A candidate for the uncapped node, and its own escape route
-----------------------------------------------------------
Report 190 established that the mechanoptotic node is acoustically saturated: at a mechanical-index
ratio of 0.966 to the *lowest beneficial* nerve dose there is no acoustic headroom to raise ``p``.
But the mechanism has a pharmacological substitute. PMID 38311578 reports that low-frequency
sonophoresis inhibits migration and raises apoptosis, that the selective Piezo1 inhibitor GsMTx-4
and Piezo1 knockdown both abolish the effect, and that **"the effects of LFS can be imitated by
Yoda1, an agonist of Piezo1 channels"**, with a patient-derived xenograft implantation model
confirming it in vivo. PMID 39107572 dosed ApoE-null mice systemically with Yoda1 and reports
raised phagocytic activity, foam-cell apoptosis and lesion regression. PMID 37214705 reports Yoda1
sensitising glioblastoma cells to TRAIL, with the temozolomide-resistant lines carrying *higher*
Piezo1 and proving *more* susceptible. A Piezo1 agonist has no acoustic dose cap, no field
geometry and no illumination depth, which is exactly the shape of node the operator requires.

**It also carries a pre-existing escape route, which this module prices rather than omits.** PMID
33546774 reports PIEZO1 recurrently mutated in **17% of 53 peripheral T-cell lymphomas**, and PMID
37969960 reports recurrent PIEZO1 mutation in angioimmunoblastic T-cell lymphoma. A node whose
mechanism requires functional Piezo1 is exposed to L2 target loss in a named fraction of cases
*before any treatment*. :func:`the_piezo1_node_has_its_own_escape_route` carries that fraction
through the operator, and under report 120's rule the mutated stratum sets the requirement.

Credit
------
The operator and its growth and rate terms are report 141's
(:mod:`canine_onc.escape.l6_cycle_conjunction`), reused unchanged. The composition is report 192's
(:mod:`canine_onc.escape.l6_marking_composition`), the measured node report 190's
(:mod:`canine_onc.escape.l6_measured_marking_fraction`), the radiation floor report 137's
(:mod:`canine_onc.escape.l6_marking_identifiability`), the dose budget report 193's
(:mod:`canine_onc.escape.l6_nonfocal_field`) and the compartment burden report 191's. Nothing is
re-derived.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_cycle_conjunction import (
    _growth_bar_per_day,
    _resident_rate_bracket,
    cycle_multiplier,
    decide_cycle_conjunction,
)
from canine_onc.escape.l6_measured_marking_fraction import decide_measured_marking_fraction
from canine_onc.escape.l6_nonfocal_field import available_per_fraction
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "PIEZO1_AGONIST_IN_VIVO_MODELS",
    "PIEZO1_MUTATED_PTCL_FRACTION",
    "PIEZO1_PTCL_COHORT",
    "UNCAPPED_NODE_INTERVALS_DAYS",
    "PhaseSchedule",
    "UncappedNodeRequirement",
    "cycle_multiplier_under_composition",
    "decide_marking_schedule",
    "marking_schedule_claim",
    "report_193_used_the_superseded_criterion",
    "sweep_two_phase_corners",
    "the_piezo1_node_has_its_own_escape_route",
    "two_phase_schedule",
    "uncapped_node_threshold",
    "what_the_schedule_does_not_establish",
]


#: Intervals at which the uncapped-node requirement is derived, in days. Daily is the shortest a
#: two-hour exposure schedule plausibly supports; weekly is report 141's reference interval.
UNCAPPED_NODE_INTERVALS_DAYS: tuple[float, float, float, float] = (1.0, 2.0, 3.0, 7.0)

#: Share of peripheral T-cell lymphomas carrying a recurrent PIEZO1 mutation, and the cohort.
#: PMID 33546774 (53 PTCL, targeted 659-gene panel); corroborated in angioimmunoblastic T-cell
#: lymphoma by PMID 37969960. HUMAN and T-LINEAGE: canine neurolymphomatosis in the reports
#: l6_site_resolution owns is predominantly B-lineage, so this transfers across both species and
#: lineage and is carried as a stratum, never as a canine rate.
PIEZO1_MUTATED_PTCL_FRACTION: float = 0.17
PIEZO1_PTCL_COHORT: int = 53

#: Independent in vivo models in which a Piezo1 agonist produced the effect this node needs.
#: PMID 38311578 (patient-derived xenograft keloid implantation, tumour volume and weight down,
#: effect abolished by Piezo1 blockade) and PMID 39107572 (ApoE-null mice, systemic Yoda1, raised
#: phagocytosis and foam-cell apoptosis, lesion regression). Neither is lymphoma and neither is
#: canine.
PIEZO1_AGONIST_IN_VIVO_MODELS: int = 2


def _report_141_weekly_multiplier() -> float:
    """Report 141's single-node weekly multiplier, read from its own decision, not retyped."""
    return float(decide_cycle_conjunction()["weekly_multiplier"])


def _report_193_threshold() -> float:
    """Report 193's per-fraction requirement, recomputed from its own function."""
    from canine_onc.escape.l6_nonfocal_field import (
        SEEDING_SHARE_GRID,
        required_at_compartment_burden,
    )

    return required_at_compartment_burden(SEEDING_SHARE_GRID[1], 4)


@dataclass(frozen=True)
class UncappedNodeRequirement:
    """The marked fraction an uncapped node must exceed to hold the compartment alone."""

    interval_days: float
    effector_rate_per_day: float
    required_fraction: float
    measured_fraction: float

    def __post_init__(self) -> None:
        if self.interval_days <= 0:
            raise ValueError("an interval is positive")
        if not 0.0 < self.required_fraction < 1.0:
            raise ValueError("a required fraction lies strictly inside (0, 1)")

    @property
    def shortfall_fold(self) -> float:
        """How far the measured node sits below the requirement."""
        return self.required_fraction / self.measured_fraction

    @property
    def measured_node_suffices(self) -> bool:
        return self.measured_fraction >= self.required_fraction


@dataclass(frozen=True)
class PhaseSchedule:
    """A dose-capped marking phase followed by an uncapped one, and where it ends."""

    label: str
    interval_days: float
    effector_rate_per_day: float
    capped_fraction: float
    capped_cycles: int
    uncapped_fraction: float
    burden_at_start: float

    def __post_init__(self) -> None:
        if self.capped_cycles < 1:
            raise ValueError("a capped phase has at least one cycle")
        if self.burden_at_start <= 1.0:
            raise ValueError("a burden of one cell or fewer makes the schedule vacuous")

    @property
    def capped_multiplier(self) -> float:
        return cycle_multiplier(
            self.capped_fraction, self.effector_rate_per_day, self.interval_days
        )

    @property
    def uncapped_multiplier(self) -> float:
        return cycle_multiplier(
            self.uncapped_fraction, self.effector_rate_per_day, self.interval_days
        )

    @property
    def burden_after_capped_phase(self) -> float:
        return self.burden_at_start * self.capped_multiplier**self.capped_cycles

    @property
    def logs_removed(self) -> float:
        return math.log10(self.burden_at_start / self.burden_after_capped_phase)

    @property
    def uncapped_phase_finishes(self) -> bool:
        return self.uncapped_multiplier < 1.0

    @property
    def cycles_to_finish(self) -> int | None:
        """Further uncapped cycles to reach one cell, or ``None`` if the burden regrows."""
        if not self.uncapped_phase_finishes:
            return None
        return math.ceil(
            math.log(self.burden_after_capped_phase) / -math.log(self.uncapped_multiplier)
        )


def report_193_used_the_superseded_criterion() -> dict[str, object]:
    """Report 193 priced the stratum on the criterion report 141 had already rejected."""
    lo, _hi = _resident_rate_bracket()
    return {
        "report_193_criterion": "(1 - p)**n * burden < 1, every cell marked at least once",
        "report_141_criterion": "[(1 - p) + p*exp(-r*dt)] * exp(g*dt) < 1, per cycle",
        "what_report_141_said_about_it": (
            "a first pass treats a marked cell as a dead cell and asks only how many cycles leave "
            "no cell unmarked; that conflates two steps"
        ),
        "why_it_matters": (
            "the superseded criterion grants perfect, permanent clearance of every marked cell "
            "and no growth, so it demands near-universal marking; the operator prices finite "
            "clearance and growth and demands far less"
        ),
        "report_193_threshold": round(_report_193_threshold(), 4),
        "operator_threshold_at_a_daily_interval": round(
            uncapped_node_threshold(1.0, lo).required_fraction, 4
        ),
        "fold_difference": round(
            _report_193_threshold() / uncapped_node_threshold(1.0, lo).required_fraction, 2
        ),
        "direction": "the arm is CLOSER than report 193 said, not further",
        "report_193_findings_that_stand": (
            "the endpoint-class defect in CANINE_TBI_BARELY_LETHAL_GY",
            "the corrected total-body budget of 9.2-10 Gy with haematopoietic rescue",
        ),
        "report_193_framing_that_does_not": (
            "that the obstruction is a per-fraction marking probability needing 0.975"
        ),
    }


def cycle_multiplier_under_composition(
    interval_days: float, effector_rate_per_day: float, *, marked_spread: float = 3.5
) -> dict[str, object]:
    """Report 141's operator at report 192's composed marked fraction."""
    radiation, worst, independent = available_per_fraction(marked_spread)
    return {
        "interval_days": interval_days,
        "effector_rate_per_day": round(effector_rate_per_day, 4),
        "marked_spread": marked_spread,
        "radiation_alone": round(
            cycle_multiplier(radiation, effector_rate_per_day, interval_days), 4
        ),
        "worst_correlation": round(
            cycle_multiplier(worst, effector_rate_per_day, interval_days), 4
        ),
        "independent": round(
            cycle_multiplier(independent, effector_rate_per_day, interval_days), 4
        ),
        "report_141_single_node_weekly": _report_141_weekly_multiplier(),
        "shrinks_at_worst_correlation": cycle_multiplier(
            worst, effector_rate_per_day, interval_days
        )
        < 1.0,
    }


def uncapped_node_threshold(
    interval_days: float, effector_rate_per_day: float
) -> UncappedNodeRequirement:
    """Marked fraction an uncapped node must exceed for the multiplier to fall below one.

    Solves ``[(1-p) + p*exp(-r*dt)] * exp(g*dt) = 1`` for ``p``. Closed form, not a search.
    """
    # Guarded here, before the arithmetic: at dt = 0 the closed form is 0/0, and the dataclass
    # validator runs too late to catch it.
    if interval_days <= 0.0:
        raise ValueError("an interval is positive")
    if effector_rate_per_day <= 0.0:
        raise ValueError("an effector rate is positive")
    growth = _growth_bar_per_day()
    decay = math.exp(-effector_rate_per_day * interval_days)
    grow = math.exp(growth * interval_days)
    required = (grow - 1.0) / (grow * (1.0 - decay))
    measured = float(decide_measured_marking_fraction()["highest_without_a_transfection"])
    return UncappedNodeRequirement(
        interval_days=interval_days,
        effector_rate_per_day=effector_rate_per_day,
        required_fraction=required,
        measured_fraction=measured,
    )


def two_phase_schedule(
    *, seeding_share: float = 1e-3, marked_spread: float = 3.5
) -> tuple[PhaseSchedule, ...]:
    """Every corner of the schedule the dose budget forces: capped phase, then uncapped."""
    lo, hi = _resident_rate_bracket()
    _radiation, worst, independent = available_per_fraction(marked_spread)
    measured = float(decide_measured_marking_fraction()["highest_without_a_transfection"])
    burden = LETHAL_BURDEN_SWEEP[1] * seeding_share
    out: list[PhaseSchedule] = []
    for corr_label, capped in (("worst correlation", worst), ("independent", independent)):
        for rate_label, rate in (("floor", lo), ("ceiling", hi)):
            for cycles in (4, 5):
                for interval in (1.0, 7.0):
                    out.append(
                        PhaseSchedule(
                            label=f"{corr_label}, {rate_label} rate, {cycles} fx, dt={interval:.0f}d",
                            interval_days=interval,
                            effector_rate_per_day=rate,
                            capped_fraction=capped,
                            capped_cycles=cycles,
                            uncapped_fraction=measured,
                            burden_at_start=burden,
                        )
                    )
    return tuple(out)


def the_piezo1_node_has_its_own_escape_route() -> dict[str, object]:
    """The candidate uncapped node is exposed to target loss before any treatment."""
    lo, _hi = _resident_rate_bracket()
    measured = float(decide_measured_marking_fraction()["highest_without_a_transfection"])
    # In the mutated stratum the Piezo1-dependent contribution is absent, so the node's marked
    # fraction there is the non-Piezo1 residue. The knockdown arm of PMID 34589605 bounds that
    # residue at the unirradiated control level, which the module does not have as a number, so
    # the stratum is priced at the pessimistic end: zero contribution.
    mutated = PIEZO1_MUTATED_PTCL_FRACTION
    return {
        "node": "Piezo1 agonism (Yoda1 class) as the pharmacological surrogate for the acoustic arm",
        "why_it_is_a_candidate": (
            "no acoustic dose cap, no field geometry, no illumination depth; PMID 38311578 reports "
            "the sonophoresis effect imitated by Yoda1, abolished by GsMTx-4 and by Piezo1 "
            "knockdown, with a patient-derived xenograft confirming it in vivo"
        ),
        "in_vivo_models": PIEZO1_AGONIST_IN_VIVO_MODELS,
        "pre_existing_escape": "L2 target loss: PIEZO1 is recurrently mutated in lymphoma",
        "mutated_fraction": mutated,
        "cohort": PIEZO1_PTCL_COHORT,
        "lineage_caveat": (
            "human T-lineage (PTCL, AITL); canine neurolymphomatosis in this platform's series is "
            "predominantly B-lineage, so the fraction transfers across species AND lineage"
        ),
        "node_fraction_in_the_mutated_stratum": 0.0,
        "multiplier_in_the_mutated_stratum_daily": round(
            cycle_multiplier(0.0, lo, 1.0), 4
        ),
        "mutated_stratum_holds_the_compartment": cycle_multiplier(0.0, lo, 1.0) < 1.0,
        "report_120_consequence": (
            "the mutated stratum is the least accessible sub-population, so it sets the "
            "requirement; a node that fails there fails for the route whatever it does elsewhere"
        ),
        "what_would_settle_it": (
            "PIEZO1 sequencing in canine neurolymphomatosis, and the marked fraction a Piezo1 "
            "agonist achieves in canine lymphoma cells at a tolerated exposure"
        ),
        "measured_acoustic_node_for_comparison": measured,
    }


def sweep_two_phase_corners() -> tuple[RobustnessResult, ...]:
    """Monte Carlo over the uncapped node's marked fraction, from measured to the RhoA ceiling.

    The bracket runs from the measured pharmacological fraction to the transfection-assisted
    fraction of PMID 34589605. It can refuse and it can admit: the thresholds derived above sit
    inside it, which is what report 150 requires of a bracket.
    """
    lo, hi = _resident_rate_bracket()
    low, high = 0.24, 0.52
    results: list[RobustnessResult] = []
    for rate_label, rate in (("floor", lo), ("ceiling", hi)):
        for interval in UNCAPPED_NODE_INTERVALS_DAYS:
            results.append(
                sweep(
                    f"{rate_label}_rate__uncapped_node__dt_{interval:.0f}d",
                    low,
                    high,
                    lambda p, _r=rate, _dt=interval: cycle_multiplier(p, _r, _dt) < 1.0,
                )
            )
    return tuple(results)


def decide_marking_schedule() -> dict[str, object]:
    """The verdict: report 141's refusal is reversed, the dose cap reinstates it."""
    lo, hi = _resident_rate_bracket()
    schedules = two_phase_schedule()
    binding = [s for s in schedules if s.effector_rate_per_day == lo]
    sweeps = sweep_two_phase_corners()
    thresholds = {
        f"dt_{dt:.0f}d": round(uncapped_node_threshold(dt, lo).required_fraction, 4)
        for dt in UNCAPPED_NODE_INTERVALS_DAYS
    }
    weekly = cycle_multiplier_under_composition(7.0, lo)
    return {
        "report_141_weekly_multiplier_single_node": _report_141_weekly_multiplier(),
        "weekly_multiplier_under_composition": weekly["independent"],
        "weekly_multiplier_at_worst_correlation": weekly["worst_correlation"],
        "report_141_refusal_is_reversed": bool(weekly["shrinks_at_worst_correlation"]),
        "but_the_dose_budget_caps_the_capped_node_at": "4 fractions at 9.2 Gy, 5 at 10 Gy",
        "logs_removed_in_the_capped_phase": {
            s.label: round(s.logs_removed, 2) for s in binding
        },
        "uncapped_phase_finishes_at_the_floor_rate": any(
            s.uncapped_phase_finishes for s in binding
        ),
        "uncapped_phase_finishes_at_the_ceiling_rate": any(
            s.uncapped_phase_finishes for s in schedules if s.effector_rate_per_day == hi
        ),
        "uncapped_node_threshold_at_the_floor_rate": thresholds,
        "measured_uncapped_node": uncapped_node_threshold(1.0, lo).measured_fraction,
        "smallest_shortfall_fold": round(
            min(uncapped_node_threshold(dt, lo).shortfall_fold
                for dt in UNCAPPED_NODE_INTERVALS_DAYS),
            2,
        ),
        "sweep_verdicts": {res.parameter: res.verdict.name for res in sweeps},
        "unanimous_in_the_closing_direction": all(res.closed_fraction == 1.0 for res in sweeps),
        "candidate_node": "Piezo1 agonism",
        "candidate_node_pre_existing_escape": PIEZO1_MUTATED_PTCL_FRACTION,
        "route_moved": False,
        "status": "SHRINKS WHILE THE DOSE BUDGET LASTS, RECOVERS AFTERWARDS, ROUTE STILL OPEN",
        "what_would_close_it": (
            "an uncapped marking node exceeding 0.3059 at a daily interval in the stratum that "
            "binds, which means both a marked fraction above the measured 0.24 and evidence that "
            "the mechanism survives in PIEZO1-mutated disease"
        ),
    }


def what_the_schedule_does_not_establish() -> tuple[str, ...]:
    """The limits, stated before the claim."""
    return (
        (
            "No pharmacokinetics for any Piezo1 agonist exists in a dog, and no penetration of "
            "the blood-nerve barrier is demonstrated for one in any species. That is the same "
            "unpriced delivery term that refused the antibody and opsonin nodes in this "
            "compartment, and nothing here pays it."
        ),
        (
            "The marked fraction a Piezo1 agonist achieves is not measured in lymphoma of any "
            "species. It is swept from the measured pharmacological 0.24 to the transfection-"
            "assisted 0.52 of PMID 34589605, and the sweep is the load-bearing step."
        ),
        (
            "The PIEZO1 mutation fraction is human and T-lineage (PMID 33546774, 53 PTCL; PMID "
            "37969960, AITL). Canine neurolymphomatosis in this platform's series is "
            "predominantly B-lineage, so 0.17 transfers across both species and lineage and is "
            "carried as a stratum rather than a canine rate."
        ),
        (
            "The mutated stratum is priced at zero node contribution, which is the pessimistic "
            "end. PMID 34589605's Piezo1-knockdown arm would bound the residue properly, but the "
            "percentage is not in the numbers this platform holds."
        ),
        (
            "Report 141's growth bar and resident effector bracket are imported unchanged. The "
            "bar is a whole-animal growth rate and report 191 rescoped the burden but not the "
            "growth term; whether the compartment's own doubling time differs is unpriced."
        ),
        (
            "The radiation and ultrasound nodes are composed per cycle as independent pathways. "
            "Independence of pathways is not independence of cells, and the worst-correlation "
            "column is the honest one throughout."
        ),
        (
            "A daily interval means a daily two-hour acoustic exposure or a daily systemic dose "
            "for the length of the uncapped phase. No canine tolerability for either schedule is "
            "cited, and report 193's immunosuppression coupling is still uncomputed."
        ),
        (
            "Report 193's corrected dose budget is used here as a cap on cycles. It was derived "
            "for healthy transplant dogs and every limitation recorded there carries forward."
        ),
    )


def marking_schedule_claim() -> Claim:
    """The claim, graded on what the operator and the transferred fractions support."""
    decision = decide_marking_schedule()
    return Claim(
        name="L6 marking schedule under composition, with a dose-capped node",
        statement=(
            "On report 141's per-cycle operator, report 192's composition reverses report 141's "
            "central refusal: the weekly multiplier at the floor effector rate falls from "
            f"{decision['report_141_weekly_multiplier_single_node']} "
            f"to {decision['weekly_multiplier_under_composition']} independent and "
            f"{decision['weekly_multiplier_at_worst_correlation']} at worst correlation, so the "
            "schedule shrinks the compartment. Report 193's corrected total-body budget caps the "
            "composition at 4-5 cycles, after which the uncapped ultrasound node alone has a "
            "multiplier above one at the binding floor rate and the compartment recovers. The "
            "marked fraction an uncapped node must exceed is "
            f"{decision['uncapped_node_threshold_at_the_floor_rate']['dt_1d']} at a daily "
            f"interval, not report 193's {_report_193_threshold():.4f}; the measured node is "
            f"{decision['measured_uncapped_node']}, a shortfall of "
            f"{decision['smallest_shortfall_fold']}-fold. Piezo1 agonism is the acoustically "
            "uncapped candidate for that node, and it carries its own pre-existing escape route: "
            f"PIEZO1 is recurrently mutated in {PIEZO1_MUTATED_PTCL_FRACTION:.0%} of "
            f"{PIEZO1_PTCL_COHORT} peripheral T-cell lymphomas, and under report 120's rule that "
            "stratum sets the requirement."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 141 operator; PMID 38311578; PMID 39107572; PMID 37214705; "
                "PMID 33546774; PMID 37969960; PMID 34589605; PMID 31807524"
            ),
            note=(
                "The operator and its rate terms are the platform's own. The Piezo1 agonist "
                "evidence is human and murine, in keloid fibroblasts, macrophages and glioma, "
                "none of it lymphoma and none of it canine. The mutation fraction is human "
                "T-lineage. The agonist's marked fraction in lymphoma is swept, not measured."
            ),
            transfer_direction=(
                "human and murine Piezo1 pharmacology and human T-cell lymphoma genetics -> "
                "canine B-lineage neurolymphomatosis"
            ),
            scope="stratum",
            scope_fraction=PIEZO1_MUTATED_PTCL_FRACTION,
            scope_basis=(
                "the PIEZO1-mutated share of peripheral T-cell lymphoma, which under report 120's "
                "least-accessible rule is the stratum that sets the requirement for a "
                "Piezo1-dependent node"
            ),
            transferred_value=PIEZO1_MUTATED_PTCL_FRACTION,
            transferred_from="PMID 33546774 (53 human peripheral T-cell lymphomas)",
            stipulated_inputs=(
                "zero node contribution in the PIEZO1-mutated stratum",
                "independence of pathways reported alongside worst correlation",
                "report 141's whole-animal growth bar applied to the compartment",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-194", "marking-schedule", "piezo1", "dose-cap"),
    )
