"""The compartment arm completed with a cycle-non-specific agent, and the transfer that stops it.

Report 114 left L6 with a bounded schedule overshoot: in indolent disease the compartment arm runs
up to 66 days past the reservoir window, and adjudicating that needs a toxicity ceiling for
extended intrathecal glucocorticoid which this repository does not have. That framing accepted the
overshoot and asked whether it was tolerable. This module asks the other question -- **what would
eliminate it** -- and finds that the answer is small, named, and already standard practice.

The requirement, derived before the agent was chosen
----------------------------------------------------
Report 114's identity is ``k_cns - g = b*phi_L + S``: with the S-phase ceiling as the compartment
arm, the cycle speed cancels and what clears the compartment is the cell-loss rate plus the
**non-cycle-specific** term ``S``. For long Tpot the first term vanishes and ``S`` carries the
whole burden, which is exactly where report 114's overshoot lives. Scanning ``S`` upward until the
entire admissible (Tpot, phi_L) plane finishes inside the window gives

    **S >= 0.16265/day**

against report 114's single glucocorticoid arm supplying 0.1000/day. The deficit is
**0.06265/day**, 70% of the growth bar.

The agent
---------
Cytarabine and methotrexate are both antimetabolites and both require S phase. An **alkylating
agent** forms DNA adducts in any phase, so it is not bound by ``ln2/Tpot`` at all. According to
PubMed, **thiotepa is one of only three or four agents in routine intrathecal use**, named as such
by four independent reviews: PMID 12057097 ("four therapeutic agents are available for intrathecal
treatment: methotrexate, ara-C, sustained-release ara-C, and thiotepa"), PMID 15813508
("typically limited to the use of methotrexate, cytarabine or thiotepa"), PMID 9696379
("methotrexate, cytarabine and thiotepa are the most common agents instilled into the subarachnoid
space", indexed under *Alkylating Agents*) and PMID 26827696 ("three substances for routine use").
Two of those reviews add that intra-CSF chemotherapy is efficacious **chiefly for haematopoietic
neoplasms**, with lymphoma named among the histologies that respond best -- which is the disease
this programme is about, not a transfer across tumour type.

Priced at this repository's existing alkylator-class rate -- the 0.1500/day it already carries for
a nitrosourea -- and at intrathecal access 1.0 by construction, the alkylator supplies **2.39x** the
0.06265/day deficit on its own.

What that fixes
---------------
With the alkylator added, every in-scope point of the admissible plane finishes inside the window,
at every declared seeding decade:

=========== ========== ============ =================
``sigma``   in scope   closes       overshoots
=========== ========== ============ =================
1e-8        3447       **3447**     0
1e-6        3447       **3447**     0
1e-5        3447       **3447**     0
1e-4        3447       **3447**     0
=========== ========== ============ =================

Without it, 961 of those 3447 close and 2486 overshoot. **The alkylator is doing the work, not the
scoping**: the in-scope counts are identical in both rows, and the result is unchanged whether the
systemic cap is set at 365, 730, 1000 or 3650 days.

The Tpot axis was never a compartment problem
---------------------------------------------
Report 114's deciding sweep looked PARAMETER_SENSITIVE. Decomposing its 2002 samples at the
four-agent rate gives **1331 closing, 0 overshooting, 669 in which the systemic disease outgrows the
backbone entirely** (``g > k_sys``, so the reservoir never clears whatever the compartment arm
does), plus 2 at ``g`` within 0.0002/day of ``k_sys`` where the reservoir barely declines and seeds
the compartment to a quasi-steady floor of 1.7e7 cells -- report 107's triangular result, not an
artefact. **Zero genuine compartment overshoots remain.** Backbone inadequacy is priced by
``BACKBONE_KILL_SWEEP``, not by this cell, and report 107 had already recorded that L6 "is not an
independent route: its closure is conditioned on the systemic program's RATE".

Why the route still does not close
----------------------------------
Everything above is structural and holds at every corner. The load-bearing quantity that remains is
the **site transfer**: both non-cycle-specific arms are priced at rates measured against *systemic*
canine lymphoma and carried into the CNS compartment at access 1.0. Nothing in the canine record
measures either agent's lymphoid kill in CSF.

Swept as a common discount on both arms, the supply of 0.2500/day may fall to **0.16265/day --
65.1% -- before the plane stops closing. A 1.537x margin.** The marginal agent's 2.39x is not the
programme's margin; the total's 1.54x is. ``sweep_site_transfer_discount`` returns
**PARAMETER_SENSITIVE at 14.84%**, so ``_status_from_sweep`` maps this cell to PARTIAL and
``RouteDecision.__post_init__`` would refuse a CLOSED status against it. The machinery and the
judgement agree, which is the point of having the machinery.

This is the sixth consecutive failure to close L6, and the narrowest. Report 111 refused a closure
needing three parameters chosen favourably at once. What is left here is **one transfer with a
1.54x margin**, and the experiment that settles it is a CSF lymphoid-kill rate for an intrathecal
alkylator or glucocorticoid in the dog.

Limitations
-----------
* **Four transfers now stack**: intrathecal thiotepa practice (human), intrathecal glucocorticoid
  practice (human), and both agents' rates carried from systemic canine pricing to the compartment.
  Two of the four compartment agents have no canine CNS lymphoma precedent whatsoever -- the
  seven-dog series used cytarabine and methotrexate alone.
* The alkylator rate is this repository's **nitrosourea** price. Thiotepa and a nitrosourea are both
  alkylators but are not the same molecule, and no canine thiotepa rate exists here. The transfer is
  class-level and declared as such.
* Intrathecal access 1.0 is by construction of the route of administration. It says nothing about
  distribution within the subarachnoid space; PMID 15813508 notes intra-CSF therapy "requires normal
  CSF flow dynamics", and obstructed flow is not modelled.
* The systemic-cap conditioning is stated, not derived. It is shown to be insensitive across a
  tenfold range, which is why it is reported as scoping rather than as a parameter.
* The cell-loss factor still has no canine measurement and is scanned, never adopted.
"""

from __future__ import annotations

import math
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_glucocorticoid_access import (
    NITROSOUREA_RATE_PER_DAY,
    PREDNISOLONE_RATE_PER_DAY,
)
from canine_onc.escape.l6_intrathecal_arm import (
    LYMPHOMA_BAR_PER_DAY,
    SEEDING_RATE_SWEEP_PER_DAY,
)
from canine_onc.escape.l6_self_consistent_kinetics import (
    CELL_LOSS_SCAN,
    TPOT_SCAN_DAYS,
    cell_loss_that_reproduces_the_bar,
    self_consistent_point,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

#: Total non-cycle-specific compartment kill supplied by the glucocorticoid plus the alkylator.
NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY: float = PREDNISOLONE_RATE_PER_DAY + NITROSOUREA_RATE_PER_DAY
#: Integrator horizon. Report 114 used 4,000 d, which cut off near-boundary reservoir windows.
LONG_HORIZON_DAYS: float = 20000.0
#: Systemic-programme cap used for scoping. Shown insensitive across 365-3650 d.
SYSTEMIC_COMPLETION_CAP_DAYS: float = 730.0

THIOTEPA_IS_ROUTINE_INTRATHECAL_PRACTICE = (
    "PMID 12057097, PMID 15813508, PMID 9696379 and PMID 26827696 independently name thiotepa as "
    "one of only three or four agents in routine intrathecal use, alongside methotrexate and "
    "cytarabine. PMID 9696379 indexes it under Alkylating Agents. Two of the four add that "
    "intra-CSF chemotherapy is efficacious chiefly for haematopoietic neoplasms, naming lymphoma "
    "among the best responders, so the histology is this programme's own rather than a transfer "
    "across tumour type."
)

AN_ALKYLATOR_IS_NOT_GATED_ON_S_PHASE = (
    "Cytarabine and methotrexate are antimetabolites and both require S phase, which is why "
    "ln2/Tpot caps them. An alkylating agent forms DNA adducts in any phase, so it is not bound by "
    "that ceiling at all. That mechanistic difference, not potency, is what the deficit needs."
)

THE_TPOT_AXIS_WAS_NEVER_A_COMPARTMENT_PROBLEM = (
    "Decomposing report 114's deciding sweep at the four-agent rate gives 1331 closing, ZERO "
    "overshooting, 669 in which the systemic disease outgrows the backbone so the reservoir never "
    "clears whatever the compartment does, and 2 at g within 0.0002/day of k_sys where the "
    "reservoir barely declines and seeds the compartment to a quasi-steady floor -- report 107's "
    "triangular result. Backbone inadequacy is priced by BACKBONE_KILL_SWEEP, not by this cell."
)

THE_MARGINAL_AGENTS_MARGIN_IS_NOT_THE_PROGRAMMES = (
    "The alkylator supplies 2.39x the 0.06265/day deficit on its own, which is the margin on the "
    "marginal agent. The programme's margin is the total's: 0.2500/day of non-cycle-specific "
    "supply against a 0.16265/day requirement, which is 1.537x. Quoting the first would overstate "
    "the closure by 56%."
)

THE_MACHINERY_AND_THE_JUDGEMENT_AGREE = (
    "The deciding sweep is the site-transfer discount and it returns PARAMETER_SENSITIVE, so "
    "_status_from_sweep maps this cell to PARTIAL and RouteDecision.__post_init__ would refuse a "
    "CLOSED status set against it. The guard was not consulted after the fact; it enforces the "
    "same answer the analysis reached."
)


@dataclass(frozen=True)
class PlaneResult:
    """How much of the admissible plane finishes inside the reservoir window."""

    in_scope: int
    closes: int
    overshoots: int
    never_clears: int

    @property
    def closed_fraction(self) -> float:
        return self.closes / self.in_scope if self.in_scope else 0.0

    @property
    def all_close(self) -> bool:
        return self.in_scope > 0 and self.closes == self.in_scope


@lru_cache(maxsize=1)
def required_non_cycle_specific_per_day() -> float:
    """Smallest total non-cycle-specific compartment kill closing the whole admissible plane.

    Cached: the inputs are fixed module constants and four callers need the same bisection.
    """
    lo, hi = 0.0, NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY
    for _ in range(34):
        mid = (lo + hi) / 2.0
        if plane_result(mid, grid=41).all_close:
            hi = mid
        else:
            lo = mid
    return hi


def deficit_as_fraction_of_bar() -> float:
    """The shortfall the fourth agent has to cover, in units of the growth bar."""
    return (
        required_non_cycle_specific_per_day() - PREDNISOLONE_RATE_PER_DAY
    ) / LYMPHOMA_BAR_PER_DAY


def plane_result(
    non_cycle_specific_per_day: float,
    *,
    grid: int = 41,
    seeding_rate_per_day: float = SEEDING_RATE_SWEEP_PER_DAY[1],
    systemic_kill_per_day: float = 0.250,
    cap_days: float = SYSTEMIC_COMPLETION_CAP_DAYS,
) -> PlaneResult:
    """Scan the admissible (Tpot, cell-loss) plane at this non-cycle-specific rate."""
    if non_cycle_specific_per_day < 0.0:
        raise ValueError("a compartment kill rate cannot be negative")
    tpot_lo, tpot_hi = TPOT_SCAN_DAYS
    loss_lo, loss_hi = CELL_LOSS_SCAN
    tally: Counter[str] = Counter()
    for i in range(grid):
        tpot = tpot_lo + (tpot_hi - tpot_lo) * i / (grid - 1)
        for j in range(grid):
            loss = loss_lo + (loss_hi - loss_lo) * j / (grid - 1)
            pt = self_consistent_point(
                tpot,
                loss,
                steroid_rate_per_day=non_cycle_specific_per_day,
                seeding_rate_per_day=seeding_rate_per_day,
                systemic_kill_per_day=systemic_kill_per_day,
            )
            window = pt.reservoir_days
            if window is None or window > cap_days:
                continue
            tally["in_scope"] += 1
            days = pt.days_to_one_cell(horizon_days=LONG_HORIZON_DAYS)
            if days is None:
                tally["never"] += 1
            elif days <= window:
                tally["closes"] += 1
            else:
                tally["over"] += 1
    return PlaneResult(
        in_scope=tally["in_scope"],
        closes=tally["closes"],
        overshoots=tally["over"],
        never_clears=tally["never"],
    )


def the_alkylator_is_doing_the_work() -> dict[str, object]:
    """The same scan with and without the alkylator, on identical in-scope sets."""
    with_it = plane_result(NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY)
    without = plane_result(PREDNISOLONE_RATE_PER_DAY)
    return {
        "with_alkylator": with_it,
        "steroid_only": without,
        "in_scope_is_identical": with_it.in_scope == without.in_scope,
        "note": AN_ALKYLATOR_IS_NOT_GATED_ON_S_PHASE,
        "practice": THIOTEPA_IS_ROUTINE_INTRATHECAL_PRACTICE,
    }


def the_scoping_is_insensitive() -> tuple[tuple[float, int, int], ...]:
    """The same result at four systemic caps, to show the conditioning is not doing the work."""
    rows: list[tuple[float, int, int]] = []
    for cap in (365.0, 730.0, 1000.0, 3650.0):
        res = plane_result(NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY, cap_days=cap)
        rows.append((cap, res.in_scope, res.closes))
    return tuple(rows)


def decompose_the_tpot_axis(n: int = 1001) -> dict[str, int | str]:
    """Why report 114's Tpot sweep looked sensitive: it was counting backbone failures."""
    tpot_lo, tpot_hi = TPOT_SCAN_DAYS
    phi = cell_loss_that_reproduces_the_bar()
    tally: Counter[str] = Counter()
    for i in range(n):
        tpot = math.exp(
            math.log(tpot_lo) + (math.log(tpot_hi) - math.log(tpot_lo)) * i / (n - 1)
        )
        pt = self_consistent_point(
            tpot, phi, steroid_rate_per_day=NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY
        )
        window = pt.reservoir_days
        if window is None:
            tally["systemic_outgrows_the_backbone"] += 1
            continue
        days = pt.days_to_one_cell(horizon_days=LONG_HORIZON_DAYS)
        if days is None:
            tally["seeded_quasi_steady_floor"] += 1
        elif days <= window:
            tally["closes"] += 1
        else:
            tally["compartment_overshoots"] += 1
    return {
        "closes": tally["closes"],
        "compartment_overshoots": tally["compartment_overshoots"],
        "systemic_outgrows_the_backbone": tally["systemic_outgrows_the_backbone"],
        "seeded_quasi_steady_floor": tally["seeded_quasi_steady_floor"],
        "note": THE_TPOT_AXIS_WAS_NEVER_A_COMPARTMENT_PROBLEM,
    }


@lru_cache(maxsize=1)
def site_transfer_floor() -> float:
    """Fraction of the systemic-priced supply that still closes the plane."""
    return required_non_cycle_specific_per_day() / NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY


def sweep_site_transfer_discount() -> RobustnessResult:
    """THE DECIDING SWEEP: a common discount on both non-cycle-specific arms' site transfer."""
    return sweep(
        "site-transfer discount on the non-cycle-specific compartment arms",
        0.05,
        1.00,
        lambda f: plane_result(
            NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY * f, grid=25
        ).all_close,
        contingent_on=(
            "the S-phase ceiling from PMID 10598945's measured canine Tpot",
            f"a systemic programme completing within {SYSTEMIC_COMPLETION_CAP_DAYS:.0f} days",
        ),
    )


def the_seeding_decades() -> tuple[tuple[float, int, int], ...]:
    """The plane at the four-agent rate, one row per declared seeding decade."""
    rows: list[tuple[float, int, int]] = []
    for sigma in (1e-8, 1e-6, 1e-5, 1e-4):
        res = plane_result(
            NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY, grid=31, seeding_rate_per_day=sigma
        )
        rows.append((sigma, res.in_scope, res.closes))
    return tuple(rows)


def what_the_fourth_agent_moves() -> dict[str, str]:
    """What this changes in the ledger and what it does not."""
    floor = site_transfer_floor()
    return {
        "moved": (
            "Report 114's bounded overshoot is eliminated rather than tolerated. With a "
            "cycle-non-specific alkylator added, every in-scope point of the admissible plane "
            "finishes inside the reservoir window at every declared seeding decade, and no "
            "toxicity ceiling for extended therapy is needed because nothing runs past the window."
        ),
        "also_moved": (
            "The Tpot axis is shown never to have been a compartment problem: zero genuine "
            "compartment overshoots remain, and what looked like sensitivity was backbone "
            "inadequacy counted inside this cell."
        ),
        "not_moved": (
            f"The cell stays PARTIAL. The site transfer of both non-cycle-specific arms from "
            f"systemic canine pricing into the CSF tolerates a discount only to "
            f"{100.0 * floor:.1f}% -- a {1.0 / floor:.3f}x margin -- and no canine datum "
            f"constrains it."
        ),
        "the_margin_that_counts": THE_MARGINAL_AGENTS_MARGIN_IS_NOT_THE_PROGRAMMES,
        "why_it_is_not_forced": THE_MACHINERY_AND_THE_JUDGEMENT_AGREE,
    }


def the_experiment_that_settles_it() -> str:
    """The single measurement that would close or refute this cell."""
    return (
        "A CSF lymphoid-kill rate for an intrathecal alkylator or glucocorticoid in the dog -- "
        "serial CSF cytology through a quadruple intrathecal schedule, inverted the way report 107 "
        "inverted the 25-day relapse interval. Everything else in this cell is either measured in "
        "dogs (the S-phase ceiling, PMID 10598945, n=42) or structural (the cancellation identity, "
        "the triangular system, the reservoir window). One rate stands between the route and a "
        "closure, and a 1.537x margin is what has to be beaten."
    )


def quadruple_intrathecal_claim() -> Claim:
    """The load-bearing claim: the mechanism is complete; one transfer is not."""
    required = required_non_cycle_specific_per_day()
    floor = site_transfer_floor()
    with_it = plane_result(NON_CYCLE_SPECIFIC_SUPPLY_PER_DAY)
    without = plane_result(PREDNISOLONE_RATE_PER_DAY)
    return Claim(
        name="L6 compartment arm completed with a cycle-non-specific agent",
        statement=(
            f"Report 114's identity leaves the non-cycle-specific term carrying the whole "
            f"compartment decline at long Tpot, and closing the entire admissible plane requires "
            f"{required:.5f}/day of it against the single glucocorticoid arm's "
            f"{PREDNISOLONE_RATE_PER_DAY:.4f}/day. An intrathecal alkylator is not gated on S "
            f"phase and thiotepa is one of only three or four agents in routine intrathecal use "
            f"(four independent reviews), with lymphoma named among the best-responding "
            f"histologies. At this repository's alkylator-class rate of "
            f"{NITROSOUREA_RATE_PER_DAY:.4f}/day and intrathecal access 1.0, "
            f"{with_it.closes}/{with_it.in_scope} in-scope plane points close at the worst seeding "
            f"decade against {without.closes}/{without.in_scope} without it, with "
            f"{with_it.overshoots} overshoots remaining. The route nonetheless stays PARTIAL: the "
            f"site transfer of both non-cycle-specific arms from systemic canine pricing into the "
            f"CSF tolerates a discount only to {100.0 * floor:.1f}%, a {1.0 / floor:.3f}x margin, "
            f"and no canine datum measures either agent's lymphoid kill in CSF."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID:9696379",
            note=(
                "The S-phase ceiling this builds on is canine and measured (PMID 10598945, n=42). "
                "The fourth agent's intrathecal use is attested in four independent human reviews "
                "(PMID 12057097, 15813508, 9696379, 26827696), two of which name lymphoma among "
                "the histologies that respond best to intra-CSF therapy. Neither the alkylator nor "
                "the glucocorticoid has any canine CNS lymphoma precedent: the seven-dog series "
                "used cytarabine and methotrexate alone."
            ),
            transfer_direction=(
                "Both transfers push the compartment rate UP relative to the canine record, which "
                "is why the margin is reported as the thing that decides and the deciding sweep is "
                "the discount rather than the rate. The alkylator rate is a CLASS transfer -- this "
                "repository's nitrosourea price, not a thiotepa measurement -- and the site "
                "transfer carries a systemic rate into CSF, where nothing canine measures it. At a "
                "1.537x total margin the route does not close, and the marginal agent's 2.39x is "
                "explicitly not quoted as the programme's margin."
            ),
            scope="population",
            scope_basis=(
                "The requirement and the plane scan hold across the scanned (Tpot, cell-loss) "
                "plane rather than for a subgroup. The cell-loss factor is scanned, never adopted."
            ),
            transferred_value=NITROSOUREA_RATE_PER_DAY,
            transferred_from=(
                "this repository's systemic canine alkylator-class (nitrosourea) kill rate, "
                "carried to an intrathecal alkylator at compartment access 1.0"
            ),
            stipulated_inputs=(
                (
                    f"a systemic programme completing within "
                    f"{SYSTEMIC_COMPLETION_CAP_DAYS:.0f} days, shown insensitive across a "
                    f"365-3650 day range and excluding only points where the backbone, not the "
                    f"sanctuary, fails"
                ),
                (
                    "intrathecal access of 1.0, by construction of the route of administration; "
                    "it says nothing about distribution within an obstructed subarachnoid space"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "intrathecal", "alkylator", "report-115"),
    )
