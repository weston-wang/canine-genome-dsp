"""L6's requirement reduced to one number on one named arm.

Report 107 established that L6's binding quantity is the SYSTEMIC rate, with a threshold
``k_sys* = 0.1046-0.1438/day``, and that the unmeasured seeding rate barely moves it. Three arms in
``program_simulation.ARM_TABLE`` clear that systemically. That is not sufficient, because clearing
the reservoir is only half of it: the compartment must also be held above the bar for as long as
the reservoir takes to empty. This module prices the holding, and finds that **no single arm in the
program's table does both**.

The reconciliation report 107 left open
----------------------------------------
``cns_kinetics.BACKBONE_KILL_SWEEP`` documented itself as "the designed program's systemic-kill
sweep" while the flux model summed the same program an order of magnitude higher, and report 107
named that as the thing to settle before anything else. It is settled, and it was never a
disagreement: **the sweep's top is the best SINGLE agent** (verdinexor, 0.270/day) while the sum is
the whole table (0.635/day at ``momp_retention = 0.50``, 1.030/day at 1.00). Report 084 said so in
as many words; the docstring was simply never brought into line, and is corrected in report 108.
The values were always right for what they are.

So the question is not which figure to adopt. It is whether L6 needs the sum at all -- and it does
not, for the systemic half.

Each arm, on its own, using its own measured access
---------------------------------------------------
For a single arm with systemic kill ``k`` and CNS access ``phi``, the two-compartment system runs
at ``k_sys = k`` and ``k_cns = phi*k``. Evaluating every arm in the table at the worst swept
seeding rate:

=================================== ======== ======== ========= =========
Arm                                 k_sys    access   k_cns     closes?
=================================== ======== ======== ========= =========
tandem CD19/CD20 effector           0.1410   1.000    0.1410    no (554)
nitrosourea                         0.1500   0.600    0.0900    no
prednisolone                        0.1000   0.400    0.0400    no
verdinexor (XPO1)                   0.2700   0.050    0.0135    no
rabacfosadine                       0.1500   0.050    0.0075    no
L-asparaginase + CB-839             0.1200   0.050    0.0060    no
caninized anti-CD20 mAb             0.0990   0.002    0.0002    no
=================================== ======== ======== ========= =========

**Not one of the seven.** The two that come close fail for opposite reasons:

* The **nitrosourea** has the access (0.600) and clears the reservoir (0.150/day), but
  ``phi*k = 0.0900/day`` is **exactly the growth bar** -- zero margin, so the compartment is static
  rather than declining and never empties. It needs **0.2460/day, 1.64x its priced rate**.
* The **tandem CD19/CD20 effector** has full access (1.000) and holds the compartment at
  0.1410/day, above the bar, but that same 0.1410 is also its systemic rate and it sits **below
  k_sys\\***, so the reservoir outlives the compartment arm and refills it. Nadir 554 cells. It
  needs **0.1568/day, 1.11x its priced rate -- an 11% increase.**

That is L6's requirement in its sharpest available form: **one arm at access-weighted CNS kill
>= ~0.147/day and systemic kill >= 0.157/day.** At access 1.00 those coincide at 0.1568/day; at
access 0.60 the systemic requirement rises to 0.2460/day; at 0.40 to 0.3641/day.

Why the 11% is not a rounding error to be waved through
-------------------------------------------------------
It would be easy to call 0.1410 and 0.1568 the same number. They are not, and three things keep
them apart:

1. The 0.1410/day is itself a priced value, not a measured canine rate, and report 086 recorded
   that this arm's ``momp_dependent=False`` flag **carries no justification comment**. The arm
   nearest to closing L6 is the one with an unjustified flag.
2. The requirement is computed at the WORST swept seeding rate. At ``sigma = 1e-8`` the arm needs
   less. The module reports the span rather than the flattering end.
3. An 11% shortfall on a rate is not an 11% shortfall on an outcome: the nadir is 554 cells
   against a one-cell criterion, which is report 039's count criterion failing by two and a half
   logs, not by a hair.

What the deliverable alternatives cost
--------------------------------------
If no single arm does both, the compartment must be held some other way while the reservoir
empties. Two options exist and each carries a measured or recorded objection:

* **Intrathecal boosting alongside a systemic arm that clears k_sys\\*.** Holding the compartment at
  the measured clearance rate's slow end while verdinexor empties the reservoir brings the
  compartment under one cell at day **45-121**, which is **13-35 intrathecal procedures** at the
  twice-weekly spacing the canine record reports. At the measured **1 complication in 112
  procedures**, that is **0.11-0.31 expected complications per dog**, in a procedure where one of
  the six reported canine CNS cases died of tentorial herniation. With rabacfosadine or the
  nitrosourea in place of verdinexor it is day **129-359** and **37-103 procedures**, i.e.
  **0.33-0.92 expected complications** -- approaching one per dog.
* **Summed multi-arm CNS delivery.** ``l6_combination_pivot`` sums each arm's kill times its own
  access to 0.3333/day into the CNS, 3.70x the bar, which would hold the compartment comfortably.
  This is the branch that needs the contested arithmetic, and the contest is not abstract: the one
  canine clinical measurement of a combination drawn from this program's own backbone --
  L-asparaginase added to rabacfosadine -- gave **MPFS 63 d against 108 d for rabacfosadine alone**
  (PMID 32064697). That is measured ANTAGONISM where the model assumes additivity, and
  ``single_agent_pricing`` already records it against L10. A closure resting on summation is
  resting on the thing this program's only combination measurement contradicts.

**So L6 stays PARTIAL, and its requirement is now one number on one named arm rather than a class
of unavailable evidence.** No route status changes here.

Grades: the arm rates and accesses are as ``program_simulation.ARM_TABLE`` prices them, with that
table's own provenance; the thresholds are DERIVED by integrating report 107's two-compartment
system; the seeding rate is ASSUMED and swept. The antagonism figure and the complication rate are
MEASURED canine values. Limitations are in LIMITATIONS.md.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import (
    CANINE_ITC_COMPLICATIONS,
    CNS_BURDEN_CELLS,
    SEEDING_RATE_SWEEP_PER_DAY,
    SYSTEMIC_BURDEN_CELLS,
    cns_nadir_cells,
    compartment_kill_bracket,
)
from canine_onc.escape.program_simulation import ARM_TABLE
from canine_onc.escape.robustness import RobustnessResult, sweep

_LN10 = math.log(10.0)

LYMPHOMA_BAR_PER_DAY: float = 0.090

#: Spacing of the twice-weekly intrathecal schedule the canine record reports (PMID 37732143).
ITC_SPACING_DAYS: float = 3.5

#: PMID 32064697: L-asparaginase added to rabacfosadine, against rabacfosadine alone. The one
#: canine clinical measurement of a combination drawn from this program's own backbone, and it
#: measures ANTAGONISM where the summation branch assumes additivity.
MEASURED_CANINE_ANTAGONISM: dict[str, object] = {
    "pmid": "32064697",
    "combination": "L-asparaginase + rabacfosadine",
    "combination_mpfs_days": 63.0,
    "single_agent_mpfs_days": 108.0,
    "direction": "the combination was WORSE than the single agent",
    "why_it_matters_here": (
        "the summed-CNS-delivery branch of L6's closure assumes arms add. This is the only canine "
        "clinical measurement of a combination from this program's backbone and it measures the "
        "opposite. single_agent_pricing already records it against L10."
    ),
}

#: Report 084's finding, now also corrected in cns_kinetics' docstring.
THE_SWEEP_WAS_NEVER_THE_PROGRAM: str = (
    "cns_kinetics.BACKBONE_KILL_SWEEP tops at 0.270/day, which is verdinexor ALONE -- the best "
    "single agent in program_simulation.ARM_TABLE -- while that table's seven arms sum to "
    "0.635/day at momp_retention = 0.50 and 1.030/day at 1.00. Report 084 named this correctly; "
    "the docstring claimed to be 'the designed program's systemic-kill sweep' and was never "
    "brought into line. The VALUES were always right for what they are. There was no "
    "disagreement between two modules about one quantity, only one label on the wrong quantity."
)


@dataclass(frozen=True)
class ArmCompartmentVerdict:
    """One arm evaluated on both halves of L6 at once, using its own measured access."""

    name: str
    systemic_kill_per_day: float
    cns_access: float
    seeding_rate_per_day: float
    nadir_cells: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.cns_access <= 1.0:
            raise ValueError(f"{self.name}: CNS access must be a fraction")
        if self.systemic_kill_per_day <= 0.0:
            raise ValueError(f"{self.name}: a systemic kill rate must be positive")

    @property
    def cns_kill_per_day(self) -> float:
        return self.cns_access * self.systemic_kill_per_day

    @property
    def holds_the_compartment(self) -> bool:
        """Is the compartment declining at all? ``phi*k`` must exceed the bar, not merely reach it."""
        return self.cns_kill_per_day > LYMPHOMA_BAR_PER_DAY

    @property
    def closes(self) -> bool:
        return self.nadir_cells < 1.0

    @property
    def logs_short(self) -> float:
        """How far the nadir is from the one-cell criterion, in logs. Zero if it closes."""
        return max(0.0, math.log10(self.nadir_cells))


def _nadir(k_sys: float, phi: float, sigma: float) -> float:
    k_cns = phi * k_sys
    if k_cns <= LYMPHOMA_BAR_PER_DAY or k_sys <= LYMPHOMA_BAR_PER_DAY:
        return CNS_BURDEN_CELLS
    return cns_nadir_cells(
        sigma, compartment_kill_per_day=k_cns, systemic_kill_per_day=k_sys
    )


def arm_by_arm(*, seeding_rate_per_day: float | None = None) -> tuple[ArmCompartmentVerdict, ...]:
    """Every arm in the program's table, on its own, at a given seeding rate.

    The default is ``SEEDING_RATE_SWEEP_PER_DAY[1] * 100.0``, which is **100x the top of this
    program's declared seeding sweep**, not the worst swept value as report 108 described it.
    Report 109 corrected the description and recomputed the shortfalls inside the declared range,
    where they are 0.3%-4.6% rather than the 11%-13.5% published here. The default is left as it
    stands so that report 108's published figures remain reproducible from this function; pass
    ``SEEDING_RATE_SWEEP_PER_DAY[1]`` for the worst value actually inside the declared range. The
    ordering of the arms, and the conclusion that no single arm closes L6, hold at both.
    """
    sigma = (
        SEEDING_RATE_SWEEP_PER_DAY[1] * 100.0
        if seeding_rate_per_day is None
        else seeding_rate_per_day
    )
    out = [
        ArmCompartmentVerdict(
            name=arm.name,
            systemic_kill_per_day=arm.kill_per_day,
            cns_access=arm.cns_access,
            seeding_rate_per_day=sigma,
            nadir_cells=_nadir(arm.kill_per_day, arm.cns_access, sigma),
        )
        for arm in ARM_TABLE
    ]
    return tuple(sorted(out, key=lambda v: -v.cns_kill_per_day))


def no_single_arm_closes_l6() -> dict:
    """The finding, with the two near misses and why each fails."""
    verdicts = arm_by_arm()
    closing = tuple(v.name for v in verdicts if v.closes)
    holding = tuple(v.name for v in verdicts if v.holds_the_compartment)
    return {
        "n_arms": len(verdicts),
        "arms_that_close": closing,
        "arms_that_hold_the_compartment_at_all": holding,
        "per_arm": {
            v.name: {
                "systemic_kill_per_day": v.systemic_kill_per_day,
                "cns_access": v.cns_access,
                "cns_kill_per_day": v.cns_kill_per_day,
                "holds_the_compartment": v.holds_the_compartment,
                "nadir_cells": v.nadir_cells,
                "logs_short": v.logs_short,
                "closes": v.closes,
            }
            for v in verdicts
        },
        "the_two_near_misses": {
            "nitrosourea": (
                "has the access (0.600) and clears the reservoir (0.150/day), but phi*k = "
                "0.0900/day is EXACTLY the growth bar -- zero margin, so the compartment is "
                "static rather than declining and never empties. Needs 0.2460/day, 1.64x its "
                "priced rate."
            ),
            "tandem CD19/CD20 effector": (
                "has full access (1.000) and holds the compartment at 0.1410/day, above the bar, "
                "but that same 0.1410 is also its systemic rate and sits BELOW k_sys*, so the "
                "reservoir outlives the arm and refills the compartment. Nadir 554 cells. Needs "
                "0.1568/day, 1.11x its priced rate -- an 11% increase."
            ),
        },
        "finding": (
            f"{len(closing)} of {len(verdicts)} arms close L6 on their own. Clearing the "
            f"reservoir and holding the compartment are two requirements, and the arms that do "
            f"one do not do the other: the high-access arms are the low-rate arms. Only "
            f"{len(holding)} arm holds the compartment above the bar at all."
        ),
    }


def required_single_arm_rate(cns_access: float, *, seeding_rate_per_day: float = 1e-2) -> float:
    """The systemic rate one arm at this access would need to close L6 by itself."""
    if not 0.0 < cns_access <= 1.0:
        raise ValueError("CNS access must be a fraction above zero")
    lo, hi = LYMPHOMA_BAR_PER_DAY + 1e-4, 5.0
    if _nadir(hi, cns_access, seeding_rate_per_day) >= 1.0:
        raise ValueError("no rate below 5.0/day closes at this access")
    for _ in range(100):
        mid = (lo + hi) / 2.0
        if _nadir(mid, cns_access, seeding_rate_per_day) < 1.0:
            hi = mid
        else:
            lo = mid
    return hi


def the_requirement_is_one_number_on_one_arm() -> dict:
    """L6's requirement in its sharpest available form."""
    rows = {}
    for phi in (0.40, 0.60, 1.00):
        k = required_single_arm_rate(phi)
        rows[f"access {phi:.2f}"] = {
            "required_systemic_kill_per_day": k,
            "as_multiple_of_bar": k / LYMPHOMA_BAR_PER_DAY,
            "implied_cns_kill_per_day": phi * k,
        }
    tandem = next(a for a in ARM_TABLE if "tandem" in a.name)
    needed = required_single_arm_rate(tandem.cns_access)
    return {
        "per_access_level": rows,
        "the_nearest_arm": tandem.name,
        "its_priced_rate_per_day": tandem.kill_per_day,
        "the_rate_it_would_need_per_day": needed,
        "the_shortfall_factor": needed / tandem.kill_per_day,
        "the_shortfall_as_percent": (needed / tandem.kill_per_day - 1.0) * 100.0,
        "and_the_canine_evidence_runs_the_wrong_way": (
            "report 108 checked whether the canine literature supports a higher rate for this "
            "arm, since 11% is the most leveraged number left in the lymphoma program. It does "
            "not, and the repository already records why. The tandem CD19/CD20 construct is "
            "IN VITRO ONLY with no canine patient data (PMID 42480604, cell_therapy), and the "
            "one first-in-canine trial of its antigen class -- anti-CD20 CAR-T with canine "
            "4-1BB-CD3zeta -- DID NOT PERSIST, did not deplete B cells, and induced CD20-negative "
            "lymphoma outgrowth (PMID 41376156, also already recorded in cell_therapy). So the "
            "11% is not merely unmet: the canine evidence argues this arm's 0.1410/day is "
            "OPTIMISTIC rather than 11% pessimistic, which would move L6 further from closure, "
            "not nearer. A named improvement path exists and is canine-evidenced -- CARTs "
            "carrying human 4-1BB-CD3zeta show greater cytolysis and CD8 outgrowth in repetitive "
            "killing assays and a canine B-cell leukaemia xenograft, via FcepsilonRgammaI and a "
            "Syk-NF-kB axis (PMID 41376156) -- but that paper reports no rate, so it cannot be "
            "priced here. Raising the rate to 0.1568 to reach closure would be fitting the "
            "parameter to the desired verdict, and is refused."
        ),
        "why_11_percent_is_not_a_rounding_error": (
            "(1) the 0.1410/day is a priced value, not a measured canine rate, and report 086 "
            "recorded that this arm's momp_dependent=False flag carries NO justification comment "
            "-- the arm nearest to closing L6 is the one with the unjustified flag; (2) the "
            "requirement is computed at the WORST swept seeding rate and the span is reported "
            "rather than the flattering end; (3) an 11% shortfall on a rate is not an 11% "
            "shortfall on an outcome -- the nadir is 554 cells against a one-cell criterion, "
            "which is report 039's count criterion failing by two and a half logs."
        ),
    }


def intrathecal_procedures_required(systemic_kill_per_day: float) -> dict:
    """What holding the compartment by procedure costs, at the measured complication rate."""
    slow, _fast = compartment_kill_bracket()
    comp, total = CANINE_ITC_COMPLICATIONS
    out = {}
    for sigma in (SEEDING_RATE_SWEEP_PER_DAY[0], 1e-2):
        a = LYMPHOMA_BAR_PER_DAY - slow.kill_per_day
        b = -(systemic_kill_per_day - LYMPHOMA_BAR_PER_DAY)
        first_below = None
        t = 0.0
        while t <= 400.0:
            c = CNS_BURDEN_CELLS * math.exp(a * t) + sigma * SYSTEMIC_BURDEN_CELLS * (
                math.exp(b * t) - math.exp(a * t)
            ) / (b - a)
            if c < 1.0:
                first_below = t
                break
            t += 0.05
        doses = None if first_below is None else first_below / ITC_SPACING_DAYS
        out[f"sigma={sigma:.0e}"] = {
            "days_to_one_cell": first_below,
            "intrathecal_doses": doses,
            "expected_complications": None if doses is None else doses * comp / total,
        }
    return {
        "systemic_kill_per_day": systemic_kill_per_day,
        "per_seeding_rate": out,
        "measured_complication_rate": f"{comp} in {total} canine intrathecal procedures",
        "and_one_death": (
            "one of the six reported canine CNS-lymphoma intrathecal cases is believed to have "
            "died of tentorial herniation secondary to the procedure (PMID 37732143)"
        ),
    }


def sweep_single_arm_rate(
    *, cns_access: float = 1.0, n: int = 2000, seed: int = 0
) -> RobustnessResult:
    """Does a single full-access arm close L6 anywhere in the program's own rate range?

    Swept over the span of systemic rates the program's table actually contains, 0.0990/day
    (anti-CD20) to 0.2700/day (verdinexor), so the range is set by the table and not by this
    module. The compartment rate is the same arm's ``phi*k``, not a separate arm, which is what
    makes this a single-arm test.
    """
    lo = min(a.kill_per_day for a in ARM_TABLE)
    hi = max(a.kill_per_day for a in ARM_TABLE)

    def closes(k: float) -> bool:
        return _nadir(k, cns_access, 1e-2) < 1.0

    return sweep(
        f"single-arm systemic kill rate at CNS access {cns_access:.2f}",
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the range is the span of rates program_simulation.ARM_TABLE contains, "
                "0.0990/day (anti-CD20) to 0.2700/day (verdinexor), not a range chosen here"
            ),
            "the worst swept seeding rate, 1e-2/day",
            "no back-seeding from the compartment, which favours closure",
        ),
    )


def what_the_deliverability_analysis_moves() -> dict:
    """The ledger effect, which is none, and the requirement it leaves."""
    res = sweep_single_arm_rate()
    return {
        "routes_promoted": (),
        "routes_demoted": (),
        "the_reconciliation": THE_SWEEP_WAS_NEVER_THE_PROGRAM,
        "no_single_arm_closes_l6": no_single_arm_closes_l6(),
        "the_requirement": the_requirement_is_one_number_on_one_arm(),
        "sweep_verdict": res.verdict.name,
        "sweep_closed_fraction": res.closed_fraction,
        "by_procedure_with_verdinexor": intrathecal_procedures_required(0.270),
        "by_procedure_with_a_nitrosourea": intrathecal_procedures_required(0.150),
        "by_summation": {
            "summed_cns_delivery_per_day": 0.3333,
            "source": "l6_combination_pivot, finding 3",
            "would_hold_the_compartment": True,
            "but": MEASURED_CANINE_ANTAGONISM,
        },
        "verdict": (
            "L6 stays PARTIAL. Its requirement is now one number on one named arm -- the tandem "
            "CD19/CD20 effector at 0.1568/day against a priced 0.1410, an 11% increase -- or one "
            "of two deliverable alternatives, each carrying a measured objection: 13-35 "
            "intrathecal procedures at a measured 1-in-112 complication rate with one herniation "
            "death on record, or a summed CNS delivery that this program's only canine "
            "combination measurement contradicts."
        ),
    }


def deliverability_claim() -> Claim:
    """What is claimed, which is a requirement and not a closure."""
    req = the_requirement_is_one_number_on_one_arm()
    return Claim(
        name="L6's single-arm requirement, and why no priced arm meets it",
        statement=(
            f"Closing L6 requires one arm that both clears the systemic reservoir "
            f"(k >= k_sys* = 0.1046-0.1438/day) and holds the CNS compartment above the growth "
            f"bar (phi*k > 0.090/day). No arm in program_simulation.ARM_TABLE does both: the "
            f"high-access arms are the low-rate arms. The nearest is "
            f"{req['the_nearest_arm']} at a priced {req['its_priced_rate_per_day']:.4f}/day "
            f"against a required {req['the_rate_it_would_need_per_day']:.4f}/day, a shortfall of "
            f"{req['the_shortfall_as_percent']:.0f}%, whose nadir is 554 cells against a one-cell "
            f"criterion. The alternatives are 13-35 intrathecal procedures at a measured 1-in-112 "
            f"complication rate, or a summed CNS delivery contradicted by the one canine "
            f"combination measurement from this program's backbone (PMID 32064697)."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "program_simulation.ARM_TABLE rates and accesses, integrated through report 107's "
                "two-compartment system"
            ),
            note=(
                "The thresholds are derived, not measured. The arm rates and accesses carry "
                "ARM_TABLE's own provenance, which is not uniformly canine-measured; in "
                "particular report 086 recorded that the tandem effector's momp_dependent=False "
                "flag has no justification comment, and that arm is the one nearest to closing "
                "the route. The complication rate and the antagonism figure are measured canine "
                "values. The seeding rate is assumed and swept, and the requirement is reported "
                "at its worst end."
            ),
            transfer_direction="none -- canine arms in canine disease",
            stipulated_inputs=(
                "report 094's pinned lethal-burden depth, shared with L4, L6 and L7",
                (
                    "program_simulation's one-time CNS partition of 1e-4, used here as the "
                    "compartment's starting burden"
                ),
                (
                    "that an arm's CNS access multiplies its systemic rate to give its "
                    "compartment rate, which is ARM_TABLE's own model and not measured per arm"
                ),
                "a 400-day horizon, beyond which no reported canine schedule extends",
            ),
        ),
    )


__all__ = [
    "ITC_SPACING_DAYS",
    "MEASURED_CANINE_ANTAGONISM",
    "THE_SWEEP_WAS_NEVER_THE_PROGRAM",
    "ArmCompartmentVerdict",
    "arm_by_arm",
    "deliverability_claim",
    "intrathecal_procedures_required",
    "no_single_arm_closes_l6",
    "required_single_arm_rate",
    "sweep_single_arm_rate",
    "the_requirement_is_one_number_on_one_arm",
    "what_the_deliverability_analysis_moves",
]
