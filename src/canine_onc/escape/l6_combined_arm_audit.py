"""The combination that closes L6 arithmetically, and the rate audit that stops it.

Reports 107 through 111 worked L6 down two paths and never crossed them. Report 107 priced the
intrathecal arm and found it refed from the systemic reservoir, then recorded the route as "not an
independent route" and moved on. Reports 109-111 went down the steroid path. **Neither ran the
intrathecal arm together with the systemic backbone**, which is the combination the route's own
evidence actually describes, and which this module runs.

It closes, and it closes robustly
---------------------------------
The intrathecal compartment rate is the largest in the programme, 0.5940-2.9701/day (6.6x-33x the
growth bar). Paired with the backbone's 0.250/day systemic rate, in report 107's own exact
two-compartment solution:

========== ========== ======================
``k_cns``  ``sigma``  days to < 1 cell
========== ========== ======================
0.5940     1e-8        50.0
0.5940     1e-6        79.0
**0.5940** **1e-4**   **107.5**
2.9701     1e-8        37.0
2.9701     1e-4        94.5
========== ========== ======================

Every corner -- slowest intrathecal rate crossed with the top of the declared seeding sweep
included -- finishes in **37 to 108 days, inside the reservoir's own 158.3 days**. So the
compartment arm adds no treatment duration whatsoever by report 111's criterion, and does so
across the whole swept space rather than in 1.62% of it. ``sweep_itc_rate_with_backbone`` and
``sweep_seeding_with_backbone`` both return ROBUSTLY_CLOSED.

This is the first complete, schedule-compatible L6 combination in the programme. It is also not a
closure, for a reason that has nothing to do with arithmetic.

Why the rate cannot carry it
----------------------------
``CYTOLOGIC_CLEARANCE_DAYS = (2.0, 10.0)`` is the sole source of that 0.5940-2.9701/day bracket:
report 107 inverted 2.580 measured logs of CSF nucleated cells over that window. Auditing the
window against the series the same module tabulates turns up three defects, in rising order of
seriousness.

**1. It is confounded with concurrent radiotherapy.** The constant's own annotation reads "CSF
neoplastic-cell clearance window after ITC **+ CNS RT**", and every case in ``ITC_CASE_SERIES``
carrying ``had_radiotherapy = True`` is one of the cases the window is drawn from. Report 106
priced a radiotherapy arm at 0.0030-0.0085/day and so could bound a confound at 1.4% of the
observed rate -- but that arm is 6 Gy half-body LDR, not CNS-directed therapy at 44 Gy, so it does
not bound this one. Nothing in this repository does.

**2. No case in the series reports clearance as an endpoint.** The five entries report time to
neurological relapse (25 d), survival with *no response reported* (3 d), survival to euthanasia for
neurological deterioration or systemic toxicity (10 d), and survival (84 d, 286 d).
``no_case_reports_cytologic_clearance`` checks this programmatically. The clearance window is a
statement in a review about cases whose tabulated endpoints are survival, so the quantity the
largest rate in the programme rests on is not in the series that justifies it.

**3. The slow end coincides with a euthanasia interval.** The window's slow end is 10 days. So is
the survival of the three dogs euthanised for neurological deterioration or systemic toxicity.
Whether those are the same dogs is not recoverable from the review, and this module does not
assert that they are -- but a clearance measured at the moment of euthanasia for neurological
deterioration would describe a compartment emptying because its host was dying, which is not a
therapeutic rate. A 2.580-log clearance and a death at the same ten days is a coincidence that has
to be excluded before the number is used, and report 107 used it without excluding it.

The correction owed to report 107
---------------------------------
Report 107 called this bracket "the largest rate in the program" and carried it forward without
flagging either the radiotherapy confound's unboundedness or the euthanasia coincidence. The
arithmetic of report 107 is untouched: the triangular-system result, the exact integrator and the
threshold systemic rate all stand, and ``cns_nadir_cells`` is what this module integrates with.
What is qualified is the **provenance of the one input**, which report 107 graded as derived from
measurement without auditing the measurement's endpoint.

So the verdict
--------------
**L6 remains PARTIAL**, and for the most specific reason it has had. There is a complete
combination -- intrathecal cytarabine/methotrexate on the compartment, the nitrosourea-and-steroid
backbone on the reservoir -- that clears the compartment inside the systemic programme's own
duration at every corner of the swept space. What it needs is not another agent, another sweep or
another model. It needs the rate it already uses to come from a series that measured clearance in
dogs that survived the window and did not receive concurrent CNS radiotherapy.

That is one study, specified exactly: **serial CSF cytology through a multi-dose canine
intrathecal schedule, without concurrent CNS radiotherapy, with the dogs alive at the end of the
window.** Every quantity this module needs is in it, and nothing in the programme substitutes for
it -- which is why reporting the route closed on the present number would be reporting a
therapeutic rate that might be a measurement of dying.

Limitations
-----------
The combination's deliverability is not priced here beyond the procedure count: at report 108's
3.5-day spacing, 108 days is roughly 31 intrathecal procedures, against a measured canine
complication rate of 1 in 112 (about 0.28 expected complications) and against one tentorial
herniation death among the six reviewed cases, whose denominators differ and are not reconciled.
The reservoir-window criterion is report 111's stated convention. Report 094's pinned depth and
report 107's one-time CNS partition of 1e-4 are carried unchanged.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_deliverability import ITC_SPACING_DAYS
from canine_onc.escape.l6_intrathecal_arm import (
    CANINE_ITC_COMPLICATIONS,
    CYTOLOGIC_CLEARANCE_DAYS,
    ITC_CASE_SERIES,
    LYMPHOMA_BAR_PER_DAY,
    SEEDING_RATE_SWEEP_PER_DAY,
    compartment_kill_bracket,
)
from canine_onc.escape.l6_schedule_closure import reservoir_clearance_days
from canine_onc.escape.l6_steroid_substitution import days_to_clear_the_compartment
from canine_onc.escape.robustness import RobustnessResult, sweep

#: The backbone's systemic rate: nitrosourea plus steroid, both acting systemically.
BACKBONE_SYSTEMIC_RATE_PER_DAY = 0.250

THE_TWO_PATHS_WERE_NEVER_CROSSED = (
    "Report 107 priced the intrathecal arm, found it refed from the reservoir, recorded L6 as "
    "'not an independent route' and moved on; reports 109-111 went down the steroid path. The "
    "intrathecal arm and the systemic backbone were never run together, although that pairing is "
    "what the route's own evidence describes. Report 107 even derived the threshold systemic rate "
    "(k_sys* = 0.1046-0.1438/day) that the backbone's 0.250/day clears, and did not take the last "
    "step."
)

REPORT_107S_RATE_IS_QUALIFIED = (
    "Report 107 called the 0.5940-2.9701/day compartment bracket 'the largest rate in the "
    "program' and carried it forward without flagging that its radiotherapy confound cannot be "
    "bounded by anything in this repository, or that its slow end coincides with a euthanasia "
    "interval in the same series. Report 107's arithmetic is untouched -- the triangular-system "
    "result, the exact integrator and the threshold systemic rate all stand, and cns_nadir_cells "
    "is what this module integrates with. What is qualified is the provenance of the one input: "
    "it was graded as derived from measurement without auditing the measurement's endpoint."
)

WHY_REPORT_106_CANNOT_BOUND_THE_CONFOUND = (
    "Report 106 priced a radiotherapy arm at 0.0030-0.0085/day, which would bound a confound at "
    "about 1.4% of the observed compartment rate. It does not apply: that arm is 6 Gy half-body "
    "low-dose-rate radiotherapy priced from PFS and OS increments in a trial that EXCLUDED CNS "
    "involvement, while the confound here is CNS-directed therapy at up to 44 Gy. Nothing in this "
    "repository bounds it, and saying otherwise would be using a number from the wrong target "
    "volume because it happens to be small."
)


@dataclass(frozen=True)
class CombinedVerdict:
    """The combined arm at one point of the swept space."""

    compartment_kill_per_day: float
    systemic_kill_per_day: float
    seeding_rate_per_day: float
    days_to_one_cell: float | None
    reservoir_days: float

    def __post_init__(self) -> None:
        if self.compartment_kill_per_day <= LYMPHOMA_BAR_PER_DAY:
            raise ValueError("a compartment arm at or below the bar holds nothing")

    @property
    def adds_no_duration(self) -> bool:
        return self.days_to_one_cell is not None and self.days_to_one_cell <= self.reservoir_days

    @property
    def intrathecal_procedures(self) -> int | None:
        """Procedures at report 108's spacing over the course the model requires."""
        if self.days_to_one_cell is None:
            return None
        return math.ceil(self.days_to_one_cell / ITC_SPACING_DAYS)


def combined_verdict(
    compartment_kill_per_day: float,
    *,
    seeding_rate_per_day: float = SEEDING_RATE_SWEEP_PER_DAY[1],
    systemic_kill_per_day: float = BACKBONE_SYSTEMIC_RATE_PER_DAY,
) -> CombinedVerdict:
    """Decide one point: intrathecal on the compartment, the backbone on the reservoir."""
    return CombinedVerdict(
        compartment_kill_per_day=compartment_kill_per_day,
        systemic_kill_per_day=systemic_kill_per_day,
        seeding_rate_per_day=seeding_rate_per_day,
        days_to_one_cell=days_to_clear_the_compartment(
            compartment_kill_per_day=compartment_kill_per_day,
            systemic_kill_per_day=systemic_kill_per_day,
            seeding_rate_per_day=seeding_rate_per_day,
            horizon_days=1200.0,
            step_days=0.5,
        ),
        reservoir_days=reservoir_clearance_days(
            systemic_kill_per_day=systemic_kill_per_day
        ),
    )


def itc_plus_backbone_schedule() -> tuple[CombinedVerdict, ...]:
    """The combination across the intrathecal bracket and the declared seeding decades."""
    slow, fast = compartment_kill_bracket()
    return tuple(
        combined_verdict(rate.kill_per_day, seeding_rate_per_day=sigma)
        for rate in (slow, fast)
        for sigma in (SEEDING_RATE_SWEEP_PER_DAY[0], 1e-6, SEEDING_RATE_SWEEP_PER_DAY[1])
    )


def sweep_itc_rate_with_backbone() -> RobustnessResult:
    """The intrathecal rate across its derived bracket, with the backbone clearing the reservoir."""
    slow, fast = compartment_kill_bracket()
    return sweep(
        "intrathecal compartment rate, paired with the systemic backbone",
        slow.kill_per_day,
        fast.kill_per_day,
        lambda k: combined_verdict(k).adds_no_duration,
        contingent_on=(
            (
                "the top of the declared seeding sweep, which is the worst value inside the "
                "declared range"
            ),
            (
                "report 111's reservoir-window criterion: a compartment arm finishing inside the "
                "systemic programme's own duration adds no schedule"
            ),
            (
                "a compartment rate whose provenance this module then audits and finds cannot "
                "carry a closure -- see the_rate_cannot_carry_a_closure()"
            ),
        ),
    )


def sweep_seeding_with_backbone() -> RobustnessResult:
    """The unmeasured seeding rate across its declared decades, at the slowest intrathecal rate."""
    slow, _fast = compartment_kill_bracket()
    lo, hi = SEEDING_RATE_SWEEP_PER_DAY
    return sweep(
        "systemic-to-CNS seeding rate, at the slowest intrathecal rate with the backbone",
        lo,
        hi,
        lambda s: combined_verdict(slow.kill_per_day, seeding_rate_per_day=s).adds_no_duration,
        contingent_on=(
            "the slow end of the intrathecal bracket, which is the conservative edge",
            "report 111's reservoir-window criterion",
            "the same unaudited compartment rate",
        ),
    )


def no_case_reports_cytologic_clearance() -> dict[str, object]:
    """Audit: not one tabulated case reports CSF clearance as its endpoint."""
    endpoints = tuple(str(c["endpoint"]) for c in ITC_CASE_SERIES)
    mentions = tuple(e for e in endpoints if "clearance" in e.lower() or "cytolog" in e.lower())
    with_rt = tuple(c for c in ITC_CASE_SERIES if c["had_radiotherapy"])
    return {
        "n_cases": len(ITC_CASE_SERIES),
        "n_dogs": sum(int(c["n_dogs"]) for c in ITC_CASE_SERIES),
        "endpoints": endpoints,
        "cases_reporting_clearance": mentions,
        "none_report_clearance": mentions == (),
        "cases_with_concurrent_radiotherapy": len(with_rt),
        "dogs_with_concurrent_radiotherapy": sum(int(c["n_dogs"]) for c in with_rt),
        "what_that_means": (
            "the clearance window that supplies the largest rate in the programme is a statement "
            "in a review about cases whose tabulated endpoints are survival and time to "
            "neurological relapse. It is not an endpoint of any case in the series that justifies "
            "it."
        ),
    }


def the_ten_days_is_also_a_euthanasia_interval() -> dict[str, object]:
    """The window's slow end and a euthanasia interval in the same series are the same number."""
    slow_end = CYTOLOGIC_CLEARANCE_DAYS[1]
    matches = tuple(
        c
        for c in ITC_CASE_SERIES
        if float(c["days"]) == slow_end
        and ("euthanis" in str(c["endpoint"]).lower() or "deterioration" in str(c["endpoint"]).lower())
    )
    return {
        "clearance_window_slow_end_days": slow_end,
        "matching_cases": tuple(str(c["case"]) for c in matches),
        "dogs_in_those_cases": sum(int(c["n_dogs"]) for c in matches),
        "the_numbers_coincide": matches != (),
        "this_module_does_not_assert_they_are_the_same_dogs": (
            "whether the dogs whose CSF cleared are the dogs euthanised at ten days is not "
            "recoverable from the review, and nothing here claims they are."
        ),
        "why_it_still_blocks": (
            "a clearance measured at the moment of euthanasia for neurological deterioration "
            "would describe a compartment emptying because its host was dying, which is not a "
            "therapeutic rate. A 2.580-log clearance and a death at the same ten days is a "
            "coincidence that has to be excluded before the number is used. Report 107 used it "
            "without excluding it."
        ),
    }


def the_rate_cannot_carry_a_closure() -> dict[str, object]:
    """The three defects, in rising order of seriousness."""
    return {
        "defect_1_confounded": (
            "CYTOLOGIC_CLEARANCE_DAYS is annotated in its own source as the clearance window "
            "after ITC + CNS RT, and every case in the series carrying had_radiotherapy = True is "
            "one the window is drawn from."
        ),
        "and_report_106_cannot_bound_it": WHY_REPORT_106_CANNOT_BOUND_THE_CONFOUND,
        "defect_2_no_case_reports_it": no_case_reports_cytologic_clearance()["what_that_means"],
        "defect_3_coincides_with_euthanasia": the_ten_days_is_also_a_euthanasia_interval()[
            "why_it_still_blocks"
        ],
        "so": (
            "the arithmetic closes across the whole swept space and the rate it closes on is not "
            "a rate this programme can stand behind. The route stays PARTIAL on provenance, not "
            "on magnitude -- which is the first time in the L6 line that the blocker has been "
            "neither a missing number nor a parameter choice."
        ),
        "report_107_correction": REPORT_107S_RATE_IS_QUALIFIED,
    }


def the_one_study_that_would_close_it() -> dict[str, object]:
    """Specified exactly, because every quantity the combination needs is in one study."""
    worst = combined_verdict(compartment_kill_bracket()[0].kill_per_day)
    numerator, denominator = CANINE_ITC_COMPLICATIONS
    procedures = worst.intrathecal_procedures or 0
    return {
        "design": (
            "serial CSF cytology through a multi-dose canine intrathecal schedule, without "
            "concurrent CNS radiotherapy, with the dogs alive at the end of the window"
        ),
        "what_it_supplies": (
            "an unconfounded compartment clearance rate measured in surviving dogs, which is the "
            "single input the combination already uses and cannot currently justify"
        ),
        "course_the_model_requires_days": worst.days_to_one_cell,
        "intrathecal_procedures_at_report_108_spacing": procedures,
        "expected_complications": procedures * numerator / denominator,
        "measured_complication_rate": f"{numerator} in {denominator}",
        "the_denominators_differ_and_are_not_reconciled": (
            "the 1-in-112 figure is a procedural complication rate from a large canine series; "
            "one tentorial herniation death occurred among the six reviewed CNS-lymphoma cases. "
            "Different populations and different denominators; this module reports both and "
            "reconciles neither."
        ),
        "nothing_in_the_programme_substitutes_for_it": True,
    }


def what_the_combined_audit_moves() -> dict[str, object]:
    """Route-status accounting. This module changes no route status."""
    return {
        "routes_whose_status_changes": (),
        "l6_before": "PARTIAL",
        "l6_after": "PARTIAL",
        "what_is_new": (
            "the first complete, schedule-compatible L6 combination in the programme: the "
            "intrathecal arm on the compartment and the nitrosourea-and-steroid backbone on the "
            "reservoir, clearing the compartment in 37-108 days against the reservoir's own 158.3 "
            "-- inside the window at EVERY corner of the swept space, where report 111's steroid "
            "route managed 1.62%."
        ),
        "why_it_is_still_not_a_closure": (
            "the compartment rate it rests on is confounded with concurrent CNS radiotherapy, is "
            "not an endpoint of any case in the series that justifies it, and has a slow end "
            "numerically equal to a euthanasia interval in that same series."
        ),
        "the_blocker_is_now_provenance_not_magnitude": True,
        "two_paths_were_never_crossed": THE_TWO_PATHS_WERE_NEVER_CROSSED,
    }


def l6_combined_arm_claim() -> Claim:
    """What is claimed: a combination that closes arithmetically on a rate that cannot carry it."""
    worst = combined_verdict(compartment_kill_bracket()[0].kill_per_day)
    rate_sweep = sweep_itc_rate_with_backbone()
    seed_sweep = sweep_seeding_with_backbone()
    audit = no_case_reports_cytologic_clearance()
    return Claim(
        name="L6's combined intrathecal-plus-backbone arm closes arithmetically and not evidentially",
        statement=(
            f"Pairing the intrathecal compartment rate (0.5940-2.9701/day, the largest in the "
            f"programme) with the backbone's {BACKBONE_SYSTEMIC_RATE_PER_DAY:.3f}/day systemic "
            f"rate clears the compartment in 37-108 days against the reservoir's own "
            f"{worst.reservoir_days:.1f}, so it adds no treatment duration by report 111's "
            f"criterion -- and does so at every corner: both sweeps return "
            f"{rate_sweep.verdict.name} ({rate_sweep.n_closed}/{rate_sweep.n_samples} on the "
            f"rate, {seed_sweep.n_closed}/{seed_sweep.n_samples} on the unmeasured seeding rate). "
            f"It is nonetheless not a closure, because the compartment rate's sole source is a "
            f"clearance window annotated as following ITC plus CNS radiotherapy, which nothing "
            f"here bounds; which no case among the {audit['n_cases']} tabulated "
            f"({audit['n_dogs']} dogs) reports as an endpoint; and whose slow end of "
            f"{CYTOLOGIC_CLEARANCE_DAYS[1]:.0f} days equals the survival of three dogs euthanised "
            f"for neurological deterioration in that same series. L6 remains PARTIAL, blocked on "
            f"provenance rather than on magnitude for the first time in this line."
        ),
        provenance=Provenance(
            grade=Grade.CONTRADICTED,
            source=(
                "PMID 37732143 and the case series it reviews, audited against "
                "l6_intrathecal_arm.ITC_CASE_SERIES; integrated through report 107's exact "
                "two-compartment solution and decided against report 111's reservoir window"
            ),
            note=(
                "Graded CONTRADICTED because the input the closure depends on is contradicted by "
                "the series that supplies it: the tabulated endpoints are survival and time to "
                "neurological relapse, not clearance, and the window's slow end coincides with a "
                "euthanasia interval. This is a correction to report 107's provenance, not to its "
                "arithmetic -- the triangular-system result, the exact integrator and the "
                "threshold systemic rate all stand, and cns_nadir_cells is what this module "
                "integrates with. Report 106's radiotherapy increment cannot bound the confound: "
                "it prices 6 Gy half-body LDR from a trial that excluded CNS involvement, against "
                "a confound of CNS-directed therapy at up to 44 Gy, and using it because it "
                "happens to be small would be borrowing a number from the wrong target volume."
            ),
            transfer_direction="none -- canine series in canine disease; the defect is endpoint provenance, not species",
            stipulated_inputs=(
                (
                    "report 111's reservoir-window criterion, a stated modelling convention "
                    "rather than a clinical threshold"
                ),
                (
                    "report 094's pinned lethal-burden depth and report 107's one-time CNS "
                    "partition of 1e-4 as the compartment's starting burden"
                ),
                (
                    "report 108's 3.5-day intrathecal spacing, used only to convert a course "
                    "length into a procedure count"
                ),
                (
                    "that the backbone's systemic rate is unaffected by adding an intrathecal "
                    "arm, which no canine combination measurement here tests"
                ),
            ),
        ),
    )


__all__ = [
    "BACKBONE_SYSTEMIC_RATE_PER_DAY",
    "REPORT_107S_RATE_IS_QUALIFIED",
    "THE_TWO_PATHS_WERE_NEVER_CROSSED",
    "WHY_REPORT_106_CANNOT_BOUND_THE_CONFOUND",
    "CombinedVerdict",
    "combined_verdict",
    "itc_plus_backbone_schedule",
    "l6_combined_arm_claim",
    "no_case_reports_cytologic_clearance",
    "sweep_itc_rate_with_backbone",
    "sweep_seeding_with_backbone",
    "the_one_study_that_would_close_it",
    "the_rate_cannot_carry_a_closure",
    "the_ten_days_is_also_a_euthanasia_interval",
    "what_the_combined_audit_moves",
]
