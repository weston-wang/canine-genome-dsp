"""L6, report 130: report 129 is retracted; the conjunction rule makes the arm robustly open.

Report 129 claimed report 128 had double-counted penetration depth, and replaced report 128's
binary reach gate with a shell-averaged coverage term ``k_eff = f_cov * k``. **That claim was
wrong and this module retracts it.**

**Why report 129 was wrong.** The platform has an established composition rule, stated in
:mod:`l6_site_resolution` and derived in report 120:

    eradication is a conjunction over sub-populations, so **the least accessible
    sub-population sets the requirement**. One sealed fraction restores the sealed
    requirement however well the rest is served.

Report 125 applied exactly that rule to refuse an arm on exactly this ground: a measured
intratumoural reach of 0.3333 "leaves two thirds of the compartment unserved, and that alone
refuses closure **at any kill rate**." Report 129 took a *spatial* reach fraction and averaged
it into the rate -- the one operation the rule forbids. A cuff beyond the penetration front is
not cleared slowly; it is not cleared at all, and it grows at the bar.

**Report 128's two conditions were not a double count.** They were two different quantities:

* the **binary reach gate** was report 120's conjunction rule, correctly applied -- there must
  be no unreached sub-population;
* the **coverage fraction** was *temporal*, and report 128 said so in its own justification:
  "each target cuff spends some fraction of its time perfused". Averaging a temporal exposure
  into a rate is legitimate, because it describes a cuff that IS reachable.

Temporal decorrelation of the flow field does not move the penetration front. A cuff at 20 mm
when the agent reaches 2 mm is never perfused, however the field fluctuates. Report 129
conflated the two readings of ``f_cov`` and relaxed the spatial one.

**The consequence is a stronger refusal, not a weaker one.** Restoring the conjunction rule
reinstates ``psi >= 0.9656`` for full spatial reach. Report 129's own Murray's-law resolution
of ``psi`` then finishes the arm off: at a per-generation velocity ratio of 0.7937 (calibre-
scaled annulus) the affordable branching is ``n <= 0.152`` generations, and at 0.6300 (constant
gap) ``n <= 0.076``. **The agent cannot pass even one bifurcation.** The sweep over generation
count returns ``ROBUSTLY_OPEN`` at 0/2002 -- the same verdict class as reports 125 and 126, not
report 128's or 129's parameter sensitivity.

**Report 126's corollary was never broken.** Report 126 held that L6 "cannot be closed by a
delivery arm at all. It can only be closed by an arm whose reach is not a geometry -- one
carried to every cell by a process without a boundary." Report 128 believed convective
periarterial influx was that boundaryless process. Murray's law shows it is not: continuity
gives convection a boundary, the penetration front, whose location is set by branching. A
process with a front is a geometry. Report 126's corollary stands unbroken, and the perivascular
arm is refused by it like the fifteen before it.

**What survives from reports 128 and 129.** The measured inputs, all of them: the murine pial
PVS velocities, the canine CSF residence, the canine CD163+ perivascular effector, the Peclet
verification, the interstitial-to-conduit velocity ratio, and Murray's law applied to the
annulus. What does not survive is report 129's averaging and the threshold it produced. Report
129's ledger entry is marked retracted rather than deleted.

Assumptions and limits
----------------------
* The conjunction rule is the platform's own and is applied here as stated. If a sub-population
  beyond the front were shown to be non-viable -- unable to re-seed -- the rule would not bind
  it, but nothing in the canine record suggests perivascular cuffs are non-viable.
* The retraction does not depend on the shell geometry, the tissue radius, or the uniform
  cuff-density premise. Those were report 129's apparatus and are now moot for the verdict:
  under the conjunction rule the requirement is full reach, whatever the depth distribution.
* Murray's law is still extended from luminal flow to the perivascular annulus on an unmeasured
  area exponent. Both bounding cases refuse the arm, so the verdict does not turn on it -- which
  is why this refusal is robust where report 129's verdict was sensitive.
* This module changes no route status. L6 was PARTIAL before and remains PARTIAL; what changes
  is that the perivascular arm's refusal is now robust rather than parameter-sensitive.
"""

from __future__ import annotations

import math

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_perivascular_convection_model import (
    coverage_threshold_for_bar,
    discount_threshold_for_depth,
)
from canine_onc.escape.l6_perivascular_coverage_correction import (
    AREA_EXPONENT_CASES,
    GENERATION_SWEEP,
    corrected_discount_threshold,
    murray_velocity_ratio_per_generation,
    psi_from_generations,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "AVERAGING_A_SPATIAL_FRACTION_IS_WHAT_THE_RULE_FORBIDS",
    "CONJUNCTION_RULE",
    "REPORT_126_COROLLARY_WAS_NEVER_BROKEN",
    "REPORT_128_WAS_NOT_DOUBLE_COUNTING",
    "REPORT_129_IS_RETRACTED",
    "WHAT_SURVIVES_FROM_128_AND_129",
    "affordable_generations_under_the_rule",
    "conjunction_claim",
    "convection_has_a_front_so_it_is_a_geometry",
    "decide_under_the_conjunction_rule",
    "retraction_record",
    "sweep_generations_under_the_rule",
    "the_arm_is_robustly_open",
    "the_two_readings_of_coverage",
]

CONJUNCTION_RULE: str = (
    "Eradication is a conjunction over sub-populations, so the least accessible sub-population "
    "sets the requirement. One sealed fraction restores the sealed requirement however well the "
    "rest is served. (Report 120; stated in l6_site_resolution; applied in report 125 to refuse "
    "an arm whose measured reach of 0.3333 'leaves two thirds of the compartment unserved, and "
    "that alone refuses closure at any kill rate'.)"
)

AVERAGING_A_SPATIAL_FRACTION_IS_WHAT_THE_RULE_FORBIDS: str = (
    "A cuff beyond the penetration front is not cleared slowly -- it is not cleared at all, and "
    "it grows at the bar. Multiplying the kill rate by the fraction of cuffs that ARE reached "
    "spreads the arm's effect over cells it never touches, which is exactly the operation "
    "report 120's rule exists to forbid and report 125 refused an arm for needing."
)

REPORT_128_WAS_NOT_DOUBLE_COUNTING: str = (
    "Report 128 imposed a binary reach gate and a coverage fraction, and report 129 called that "
    "one quantity counted twice. They are two quantities. The reach gate is the conjunction "
    "rule: there must be no unreached sub-population. The coverage fraction is TEMPORAL, as "
    "report 128's own justification says -- 'each target cuff spends some fraction of its time "
    "perfused' -- and a temporal exposure legitimately averages into a rate for a cuff that is "
    "reachable. Temporal decorrelation does not move the penetration front."
)

REPORT_129_IS_RETRACTED: str = (
    "Report 129's central claim -- that report 128's transport leg double-counted penetration "
    "depth, and that the binding threshold is psi >= 0.1086 rather than psi >= 0.9656 -- is "
    "withdrawn. It rested on averaging a spatial reach fraction into the kill rate, which the "
    "platform's own composition rule forbids. Its ledger entry CP-104 is marked retracted rather "
    "than deleted, and its module and report remain in the tree as the record of the error."
)

REPORT_126_COROLLARY_WAS_NEVER_BROKEN: str = (
    "Report 126 held that L6 cannot be closed by a delivery arm at all, and can only be closed "
    "by 'an arm whose reach is not a geometry -- one carried to every cell by a process without "
    "a boundary'. Report 128 believed convective periarterial influx was that process. "
    "Continuity and Murray's law show it is not: convection along a branching tree has a "
    "penetration front, and a process with a front is a geometry. The corollary stands unbroken "
    "and the perivascular arm is refused by it like the fifteen before it."
)

WHAT_SURVIVES_FROM_128_AND_129: str = (
    "Every measured input survives: the murine pial PVS velocities, the canine CSF residence "
    "time, the canine CD163+ perivascular effector, the Peclet verification that advection "
    "dominates, the conduit-to-interstitium velocity ratio, and Murray's law applied to the "
    "annulus -- which is report 129's contribution and is what finishes the arm off. What does "
    "not survive is report 129's averaging and the threshold it produced."
)


def the_two_readings_of_coverage() -> dict[str, object]:
    """The conflation at the heart of report 129's error."""
    return {
        "temporal": (
            "the fraction of time a REACHED cuff is perfused; averaging into the rate is "
            "legitimate, because it describes a cuff the agent does arrive at"
        ),
        "spatial": (
            "the fraction of cuffs lying within the penetration front; averaging into the rate "
            "is forbidden, because cuffs outside receive zero and grow at the bar"
        ),
        "report_128_meant": "temporal",
        "report_129_treated_it_as": "spatial, and averaged it anyway",
        "why_the_distinction_is_not_pedantic": (
            "temporal decorrelation of the flow field does not move the penetration front. A "
            "cuff at 20 mm when the agent reaches 2 mm is never perfused, however the field "
            "fluctuates"
        ),
        "the_rule_that_settles_it": CONJUNCTION_RULE,
    }


def affordable_generations_under_the_rule(area_exponent: float) -> float:
    """Bifurcations the arm can absorb when full spatial reach is required."""
    psi_star = discount_threshold_for_depth()
    if psi_star >= 1.0:
        return 0.0
    return math.log(psi_star) / math.log(murray_velocity_ratio_per_generation(area_exponent))


def convection_has_a_front_so_it_is_a_geometry() -> dict[str, object]:
    """Why report 126's corollary is not broken by a convective arm."""
    return {
        "report_126_asked_for": (
            "an arm whose reach is not a geometry -- one carried to every cell by a process "
            "without a boundary"
        ),
        "report_128_believed": "convective periarterial influx was that boundaryless process",
        "why_it_is_not": (
            "continuity sets bulk velocity as Q/A, and total cross-sectional area grows with "
            "every bifurcation, so velocity decays geometrically with branching and the agent "
            "stops at a front. A process with a front is a geometry"
        ),
        "affordable_generations": {
            label: affordable_generations_under_the_rule(exponent)
            for exponent, label in AREA_EXPONENT_CASES
        },
        "cannot_pass_one_bifurcation": all(
            affordable_generations_under_the_rule(e) < 1.0 for e, _ in AREA_EXPONENT_CASES
        ),
        "corollary_stands": True,
    }


def sweep_generations_under_the_rule(area_exponent: float = 2.0) -> RobustnessResult:
    """Sweep branching with full spatial reach required, as the conjunction rule demands."""
    psi_star = discount_threshold_for_depth()

    def closes(generations: float) -> bool:
        return psi_from_generations(generations, area_exponent) >= psi_star

    return sweep(
        "arterial generations with full spatial reach required (conjunction rule)",
        *GENERATION_SWEEP,
        closes,
        contingent_on=(
            "report 120's conjunction rule over sub-populations",
            f"Murray's law with PVS area exponent {area_exponent}",
            ("slowest measured pial PVS velocity and shortest canine CSF residence"),
        ),
    )


def retraction_record() -> dict[str, object]:
    """What report 129 claimed, why it is withdrawn, and what is kept."""
    return {
        "retracted_report": 129,
        "retracted_claim_id": "CP-104",
        "retracted_threshold_psi": corrected_discount_threshold(),
        "reinstated_threshold_psi": discount_threshold_for_depth(),
        "over_credit_fold": discount_threshold_for_depth() / corrected_discount_threshold(),
        "over_credit_generations": (
            math.log(corrected_discount_threshold())
            / math.log(murray_velocity_ratio_per_generation(2.0))
            - affordable_generations_under_the_rule(2.0)
        ),
        "why_withdrawn": AVERAGING_A_SPATIAL_FRACTION_IS_WHAT_THE_RULE_FORBIDS,
        "report_128_vindicated": REPORT_128_WAS_NOT_DOUBLE_COUNTING,
        "what_is_kept": WHAT_SURVIVES_FROM_128_AND_129,
        "module_and_report_remain_in_tree": True,
        "deleted_nothing": (
            "report 129's module, report and ledger entry stay in the record; the entry is "
            "marked retracted. A platform that deletes its errors cannot be audited for them"
        ),
        "three_iterations_on_one_arm": (
            "128 priced it and refused it as parameter-sensitive; 129 mis-corrected it and "
            "refused it as parameter-sensitive on a looser threshold; 130 restores the rule and "
            "refuses it robustly. The verdict never moved off OPEN, but only the third reading "
            "refuses it for the right reason"
        ),
    }


def decide_under_the_conjunction_rule() -> dict[str, object]:
    """The decision with report 120's rule restored: ROBUSTLY OPEN."""
    swept = sweep_generations_under_the_rule()
    return {
        "route": "L6",
        "object": (
            "perivascular residue, convective arm, judged under report 120's conjunction rule"
        ),
        "status": "OPEN",
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "verdict": swept.verdict.name,
        "closed": f"{swept.n_closed}/{swept.n_samples}",
        "required_psi_full_reach": discount_threshold_for_depth(),
        "temporal_coverage_threshold_unchanged": coverage_threshold_for_bar(),
        "affordable_generations_d2": affordable_generations_under_the_rule(2.0),
        "affordable_generations_d1": affordable_generations_under_the_rule(1.0),
        "cannot_pass_one_bifurcation": True,
        "verdict_class_matches_reports_125_and_126": swept.n_closed == 0,
        "stronger_refusal_than_128_or_129": (
            "both of those returned PARAMETER_SENSITIVE, meaning the structure permitted "
            "closure. Under the conjunction rule the structure does not permit it: no value of "
            "the branching count closes the arm under either area exponent"
        ),
        "route_status_change": "none -- L6 was PARTIAL and remains PARTIAL",
        "what_would_close_it": (
            "nothing in this arm class. Report 126's corollary names what would: an arm carried "
            "to every cell by a process without a front. Convection has a front, so the search "
            "must move to a mechanism that is not transport-limited at all -- an effector that "
            "is already resident at every cuff, or a systemic agent the barrier does not exclude"
        ),
        "and_what_would_not": (
            "a faster conduit velocity, a longer residence, a smaller agent, or a vasomotor "
            "lever. Each moves the front outward by a bounded factor and the conjunction rule "
            "requires the front to encompass the whole compartment"
        ),
    }


def conjunction_claim() -> Claim:
    """The gradeable claim: the arm is robustly refused, and report 129 is withdrawn."""
    swept = sweep_generations_under_the_rule()
    return Claim(
        name="the_perivascular_convective_arm_is_robustly_open_and_report_129_is_retracted",
        statement=(
            "Report 129 claimed report 128 double-counted penetration depth and relaxed the "
            f"binding threshold from psi >= {discount_threshold_for_depth():.4f} to psi >= "
            f"{corrected_discount_threshold():.4f}. That claim is withdrawn: it averaged a "
            "spatial reach fraction into the kill rate, which report 120's conjunction rule "
            "forbids and which report 125 had already refused an arm for needing. Report 128's "
            "two conditions were not one quantity twice -- the reach gate is the conjunction "
            "rule and the coverage fraction is temporal. Restoring the rule reinstates full "
            "spatial reach as the requirement, and report 129's own Murray's-law resolution then "
            "refuses the arm outright: the affordable branching is "
            f"{affordable_generations_under_the_rule(2.0):.3f} generations for a calibre-scaled "
            f"annulus and {affordable_generations_under_the_rule(1.0):.3f} for a constant gap, "
            "so the agent cannot pass even one bifurcation. The sweep returns "
            f"{swept.verdict.name} at {swept.n_closed}/{swept.n_samples}. Report 126's corollary "
            "is therefore unbroken: convection along a branching tree has a penetration front, "
            "and a process with a front is a geometry."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 120's conjunction rule as stated in l6_site_resolution and applied in "
                "report 125; report 126's corollary in l6_spatial_coverage_ceiling; report 128's "
                "measured inputs (murine pial PVS velocities PMID 36989300, canine CSF "
                "residence, canine CD163+ perivascular effector PMID 23651736, CD47/SIRPalpha "
                "arm rate); report 129's Murray's-law resolution of the velocity discount. No "
                "new measurement is introduced"
            ),
            note=(
                "this is a retraction of the platform's own immediately preceding report and "
                "introduces no measurement. It does not depend on report 129's shell geometry, "
                "tissue radius or uniform cuff-density premise, all of which become moot once "
                "full reach is the requirement. Murray's law is still extended from luminal flow "
                "to the perivascular annulus on an unmeasured area exponent, but both bounding "
                "cases refuse the arm, which is why this refusal is robust where report 129's "
                "was sensitive. The rule would not bind a sub-population shown to be non-viable; "
                "nothing in the canine record suggests perivascular cuffs are. No route status "
                "changes: L6 was PARTIAL and remains PARTIAL."
            ),
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "perivascular", "retraction", "report_130", "negative_result"),
    )


def the_arm_is_robustly_open() -> str:
    """One sentence, so the retraction cannot be mistaken for progress toward closure."""
    return (
        "Report 129 is retracted for averaging a spatial reach fraction into the kill rate, "
        "which report 120's conjunction rule forbids; with the rule restored the convective "
        "perivascular arm is ROBUSTLY_OPEN at 0/2002, unable to pass even one arterial "
        "bifurcation, report 126's corollary stands unbroken, and L6 remains PARTIAL with the "
        "lymphoma conjunction NOT DURABLE."
    )
