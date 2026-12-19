"""The remaining ratio is in the experiment's OTHER arm.

Report 100 reduced the phagocytic arm to one quantity: ``epsilon >= 0.077-0.273``, how engulfable
CD47 blockade makes a viable lymphoma cell relative to an apoptotic one. It recorded that
quantity as unmeasured. It is not: **the control arm of the same experiment measures it**, and
the derivation needs almost nothing.

The clean part needs no effector quantity at all
--------------------------------------------------
PMID 27856424's disseminated model ran two arms from the same 100,000-cell injection. Untreated
animals grew to morbidity in about three weeks; treated animals went to extinction inside the
fourteen treated days. If the only thing treatment changed is the rate at which macrophages
remove tumour cells, then the **added clearance is just the difference of the two net rates**:

    added = g_untreated + r_treated

No effector density, no throughput, no growth fraction. Two measured arms, subtracted. Over the
whole admissible region -- seeding fraction, lethal burden -- that difference lands at **1.03 to
1.30 per day**, and it is strikingly stable because the two terms trade off: a smaller seeding
fraction lowers the treated rate and raises the untreated one by almost the same amount.

Turning it into a canine number
--------------------------------
The objection reports 098-100 kept raising is that a murine-host rate is not a canine rate. The
fix is to transfer a **dimensionless ratio** rather than a rate:

    response_ratio = added_clearance / spontaneous_clearance = (g + r) / (b - g)

The denominator is report 100's identity applied to the xenograft. Dividing normalises out
exactly what differs between the two hosts -- effector abundance, per-macrophage throughput and
compartment -- and leaves the fold-increase in clearance that blocking the CD47 axis produces.
Multiplying that ratio by the dog's own measured spontaneous clearance gives a canine rate.

Over the admissible region the ratio runs **1.35 to 39.5**, and the conservative end is the one
that matters: at the minimum ratio and the dog's slowest admissible clearance, the arm adds
**0.444/day -- 4.94x the 0.090/day bar.**

A correction report 100 owes
-----------------------------
Report 100 called ``b - g`` the clearance *capacity*. It is not. It is the clearance the
compartment **performs**, which bounds capacity from below. The direction is harmless -- a lower
bound on capacity makes report 100's ``epsilon`` threshold an upper bound on what is required, so
its conclusion holds -- but the word was wrong and the distinction matters here, because the
response ratio exceeding 1.0 is only coherent if the spontaneous flux was *not* capacity-limited.
It was not: blockade recruits spare capacity, which is what a ratio above one means.

The degenerate corner, flagged rather than used
-------------------------------------------------
The ratio's upper tail comes from draws where ``b - g`` approaches zero, i.e. where the
xenograft's birth rate barely exceeds its net growth so there is almost no spontaneous clearance
to divide by. A ratio with a vanishing denominator is not a large effect, it is an unstable
quotient. This module reports the **minimum** over the region and treats the tail as an artifact
-- the same unphysical-endpoint discipline report 094 applied to report 059 and report 098
applied to its own seeding sweep.

What this does and does not settle
-----------------------------------
It settles the magnitude. At the corner where report 095 found L4, L5, L6, L7 and L8 all fail
together, the arm delivers multiples of the bar rather than fractions of it, and it does so from
two arms of one canine-target experiment plus one canine growth fraction.

It does not settle the stroma retention. That term is still swept, and this module reports where
the corner turns on it, at the platform's own convention for an immune effector arm and at the
mechanistic value, without choosing between them. **It changes no route status**: statuses are
``ClosureLedger``'s to set on graded evidence, and the transfer here is graded TRANSFERRED with
its stipulation declared, not asserted as canine measurement.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import (
    CD47_ENGRAFTED_CELLS,
    CD47_TREATMENT_DAYS,
    CONTROL_MORBIDITY_DAYS,
    DISSEMINATION_DETECTION_FLOOR_CELLS,
    LETHAL_BURDEN_SWEEP,
    SEEDING_FRACTION_SWEEP,
    SHARED_CORNER_TRAITS,
    cd47_arm,
)
from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.l8_clearance_mass_balance import (
    CELL_CYCLE_SWEEP_HOURS,
    KI67_EXCLUDING_MACROPHAGES,
    clearance_capacity,
)
from canine_onc.escape.program_simulation import TRAITS, state_kill_per_day

__all__ = [
    "IMMUNE_EFFECTOR_ADHERENT_RETENTION",
    "REPORT_100_TERMINOLOGY_CORRECTED",
    "ResponseRatioDraw",
    "added_clearance_bracket",
    "canine_added_clearance",
    "response_ratio_region",
    "the_corner_with_the_response_ratio",
    "the_degenerate_tail_is_an_artifact_not_an_effect",
    "what_the_response_ratio_moves",
]

#: The platform's own convention for an immune effector arm's stroma retention: both the
#: caninized anti-CD20 mAb and the tandem CD19/CD20 effector carry 0.80 in ``ARM_TABLE``.
#: Used so the phagocytic arm is held to a value this repository already applies, rather than
#: one invented for it.
IMMUNE_EFFECTOR_ADHERENT_RETENTION: float = 0.80

#: The word report 100 used wrongly, corrected here.
REPORT_100_TERMINOLOGY_CORRECTED: str = (
    "report 100 called b - g the clearance CAPACITY. It is the clearance the compartment "
    "PERFORMS, which bounds capacity from below. A lower bound on capacity makes report 100's "
    "epsilon threshold an upper bound on the requirement, so its conclusion stands, but the "
    "distinction matters here: a response ratio above 1.0 is coherent only because the "
    "spontaneous flux was not capacity-limited."
)


@dataclass(frozen=True)
class ResponseRatioDraw:
    """One admissible parameter combination and the response ratio it implies."""

    seeding_fraction: float
    lethal_burden_cells: float
    cell_cycle_hours: float
    untreated_net_per_day: float
    treated_net_per_day: float
    added_clearance_per_day: float
    spontaneous_clearance_per_day: float
    response_ratio: float

    def __post_init__(self) -> None:
        if self.spontaneous_clearance_per_day <= 0:
            raise ValueError(
                "a non-positive spontaneous clearance leaves nothing to divide by; the draw is "
                "inadmissible rather than infinitely favourable"
            )
        if self.added_clearance_per_day <= 0:
            raise ValueError("added clearance must be positive to be a response")


def added_clearance_bracket() -> dict[str, float | str]:
    """The difference of the two measured net rates. No effector quantity enters.

    Untreated animals grow at ``g``; treated animals shrink at ``r``. If treatment changed only
    the clearance rate, the added clearance is ``g + r``. The two terms trade off against the
    unknown seeding fraction, which is why the sum is stable where each alone is not.
    """
    values: list[float] = []
    for f in SEEDING_FRACTION_SWEEP:
        seeded = f * CD47_ENGRAFTED_CELLS
        if seeded < DISSEMINATION_DETECTION_FLOOR_CELLS:
            continue
        treated = math.log(10.0) * math.log10(seeded) / CD47_TREATMENT_DAYS
        for lethal in LETHAL_BURDEN_SWEEP:
            untreated = math.log(lethal / seeded) / CONTROL_MORBIDITY_DAYS
            values.append(untreated + treated)
    return {
        "added_clearance_floor_per_day": min(values),
        "added_clearance_ceiling_per_day": max(values),
        "spread_as_a_fraction_of_the_floor": (max(values) - min(values)) / min(values),
        "multiple_of_bar_at_the_floor": min(values) / LYMPHOMA_BAR_PER_DAY,
        "why_it_is_stable": (
            "a smaller seeding fraction lowers the treated rate and raises the untreated one by "
            "almost the same amount, so the sum barely moves across three orders of magnitude of "
            "the one parameter the experiment leaves free"
        ),
        "what_does_not_enter": (
            "effector density, per-macrophage throughput and growth fraction. Two measured arms, "
            "subtracted."
        ),
    }


def response_ratio_region() -> tuple[ResponseRatioDraw, ...]:
    """Sweep the admissible region and return every draw's response ratio.

    Inadmissible draws -- those whose xenograft birth rate does not exceed its net growth, so
    there is no spontaneous clearance -- are dropped rather than counted as favourable.
    """
    out: list[ResponseRatioDraw] = []
    cycle_hours = (16.0, 20.0, 24.0, 36.0, 48.0)
    for f in SEEDING_FRACTION_SWEEP:
        seeded = f * CD47_ENGRAFTED_CELLS
        if seeded < DISSEMINATION_DETECTION_FLOOR_CELLS:
            continue
        treated = math.log(10.0) * math.log10(seeded) / CD47_TREATMENT_DAYS
        for lethal in LETHAL_BURDEN_SWEEP:
            untreated = math.log(lethal / seeded) / CONTROL_MORBIDITY_DAYS
            for tc in cycle_hours:
                birth = KI67_EXCLUDING_MACROPHAGES / (tc / 24.0)
                spontaneous = birth - untreated
                if spontaneous <= 0:
                    continue
                out.append(
                    ResponseRatioDraw(
                        seeding_fraction=f,
                        lethal_burden_cells=lethal,
                        cell_cycle_hours=tc,
                        untreated_net_per_day=untreated,
                        treated_net_per_day=treated,
                        added_clearance_per_day=untreated + treated,
                        spontaneous_clearance_per_day=spontaneous,
                        response_ratio=(untreated + treated) / spontaneous,
                    )
                )
    if not out:
        raise ValueError("no admissible draws; the sweep bounds are inconsistent")
    return tuple(out)


def the_degenerate_tail_is_an_artifact_not_an_effect() -> dict[str, object]:
    """The large ratios come from a vanishing denominator, and are not used."""
    draws = response_ratio_region()
    worst = max(draws, key=lambda d: d.response_ratio)
    best = min(draws, key=lambda d: d.response_ratio)
    return {
        "ratio_floor": best.response_ratio,
        "ratio_ceiling": worst.response_ratio,
        "ceiling_spontaneous_clearance_per_day": worst.spontaneous_clearance_per_day,
        "floor_spontaneous_clearance_per_day": best.spontaneous_clearance_per_day,
        "why_the_ceiling_is_discarded": (
            "the largest ratios occur where the xenograft's birth rate barely exceeds its net "
            "growth, so the spontaneous clearance being divided by approaches zero. That is an "
            "unstable quotient, not a large effect."
        ),
        "what_is_used": (
            "the minimum over the region, which is the conservative bound on how much blockade "
            "adds"
        ),
        "the_precedent": (
            "the same unphysical-endpoint discipline report 094 applied to report 059's "
            "zero-depth sampling and report 098 applied to its own single-cell seeding tail"
        ),
    }


def canine_added_clearance() -> dict[str, float | str]:
    """Transfer the ratio, not the rate, and multiply by the dog's own clearance."""
    draws = response_ratio_region()
    ratio_floor = min(d.response_ratio for d in draws)
    slow = clearance_capacity(cell_cycle_hours=CELL_CYCLE_SWEEP_HOURS[1]).loss_per_day
    fast = clearance_capacity(cell_cycle_hours=CELL_CYCLE_SWEEP_HOURS[0]).loss_per_day
    floor = ratio_floor * slow
    return {
        "response_ratio_floor": ratio_floor,
        "canine_spontaneous_clearance_floor_per_day": slow,
        "canine_spontaneous_clearance_ceiling_per_day": fast,
        "canine_added_clearance_floor_per_day": floor,
        "canine_added_clearance_at_fast_cycle_per_day": ratio_floor * fast,
        "multiple_of_bar_at_the_floor": floor / LYMPHOMA_BAR_PER_DAY,
        "what_is_transferred": (
            "a dimensionless fold-increase in clearance, not a rate. Dividing by the host's own "
            "spontaneous clearance normalises out effector abundance, per-macrophage throughput "
            "and compartment -- exactly what differs between an NSG mouse and a dog."
        ),
        "the_stipulation": (
            "that the fold-increase blockade produces is conserved between a murine and a canine "
            "macrophage compartment acting on the same canine target. Argued upward, because the "
            "blocking agent was engineered against CANINE CD47 and meets its cognate "
            "higher-affinity axis in the dog, but not measured."
        ),
    }


def the_corner_with_the_response_ratio(
    *, adherent_retention: float = IMMUNE_EFFECTOR_ADHERENT_RETENTION
) -> dict[str, float | bool | str]:
    """What the five-route corner becomes once the arm carries the derived rate."""
    traits = dict.fromkeys(TRAITS, False)
    for name in SHARED_CORNER_TRAITS:
        traits[name] = True
    base = state_kill_per_day(EXTENDED_ARM_TABLE, traits, in_cns=False, momp_retention=0.01)
    rate = float(canine_added_clearance()["canine_added_clearance_floor_per_day"])
    arm = cd47_arm(net_rate_per_day=rate, adherent_retention=adherent_retention)
    total = state_kill_per_day(
        (*EXTENDED_ARM_TABLE, arm), traits, in_cns=False, momp_retention=0.01
    )
    threshold = (LYMPHOMA_BAR_PER_DAY - base) / rate
    return {
        "corner": " + ".join(SHARED_CORNER_TRAITS),
        "program_without_the_arm_per_day": base,
        "arm_rate_per_day": rate,
        "adherent_retention_used": adherent_retention,
        "program_with_the_arm_per_day": total,
        "multiple_of_bar": total / LYMPHOMA_BAR_PER_DAY,
        "clears_the_bar": total >= LYMPHOMA_BAR_PER_DAY,
        "adherent_retention_threshold": threshold,
        "the_retention_is_still_swept": (
            "0.80 is this repository's own value for an immune effector arm -- both the "
            "caninized anti-CD20 mAb and the tandem CD19/CD20 effector carry it -- so the "
            "phagocytic arm is held to a convention already applied here rather than one "
            "invented for it. The mechanistic case for a higher value is that adherent_retention "
            "encodes CAM-DR, a resistance of apoptosis, which has no purchase on engulfment; "
            "that case is an argument and the term stays swept."
        ),
    }


def what_the_response_ratio_moves() -> tuple[Claim, ...]:
    """Graded claims. The magnitude is settled; the retention is not, and nothing is promoted."""
    added = added_clearance_bracket()
    canine = canine_added_clearance()
    corner = the_corner_with_the_response_ratio()
    return (
        Claim(
            name="the_added_clearance_is_the_difference_of_two_measured_arms",
            statement=(
                f"Untreated animals grew at g and treated animals shrank at r from the same "
                f"100,000-cell injection, so the clearance blockade added is g + r -- "
                f"{float(added['added_clearance_floor_per_day']):.4f} to "
                f"{float(added['added_clearance_ceiling_per_day']):.4f} per day across the whole "
                f"admissible region, a spread of only "
                f"{float(added['spread_as_a_fraction_of_the_floor']):.1%} of the floor. No "
                f"effector density, throughput or growth fraction enters."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source="PMID 27856424, both arms of the disseminated CLBL-1 model",
                note=(
                    "Two measured arms subtracted. Its one assumption is that treatment changed "
                    "the clearance rate and not the birth rate, which is what a phagocytic "
                    "mechanism asserts and what the absence of any antiproliferative claim in "
                    "the source supports."
                ),
            ),
            tags=("L4", "L5", "L6", "L7", "L8", "arm"),
        ),
        Claim(
            name="a_dimensionless_ratio_is_what_transfers_between_hosts",
            statement=(
                f"Dividing the added clearance by the host's own spontaneous clearance gives a "
                f"fold-increase that normalises out effector abundance, throughput and "
                f"compartment. Its floor over the admissible region is "
                f"{float(canine['response_ratio_floor']):.4f}, and multiplying by the dog's "
                f"slowest admissible spontaneous clearance gives "
                f"{float(canine['canine_added_clearance_floor_per_day']):.4f}/day -- "
                f"{float(canine['multiple_of_bar_at_the_floor']):.2f}x the "
                f"{LYMPHOMA_BAR_PER_DAY}/day bar."
            ),
            provenance=Provenance(
                grade=Grade.TRANSFERRED,
                source="PMID 27856424 both arms; PMID 33816589 canine growth fraction",
                note=(
                    "The transferred object is a ratio, not a rate, which is why it survives the "
                    "objection that a murine-host rate is not a canine one. Direction is argued "
                    "upward -- the blocker was engineered against canine CD47 and meets its "
                    "cognate higher-affinity axis in the dog, and the NSG host lacks lymph nodes "
                    "entirely -- but the conservation of the fold-increase is a stipulation."
                ),
                transfer_direction="murine host effector -> canine host effector, ratio conserved",
                transferred_value=float(canine["response_ratio_floor"]),
                transferred_from=(
                    "PMID 27856424 disseminated CLBL-1 model: untreated cohort to morbidity by "
                    "about 21 days, treated cohort to extinction within 14 treated days"
                ),
                stipulated_inputs=(
                    (
                        "that the fold-increase in macrophage clearance produced by CD47 "
                        "blockade is conserved between a murine and a canine macrophage "
                        "compartment acting on the same canine target"
                    ),
                ),
            ),
            tags=("L4", "L5", "L6", "L7", "L8", "transfer"),
        ),
        Claim(
            name="at_the_deciding_corner_the_arm_delivers_multiples_of_the_bar",
            statement=(
                f"At report 095's corner -- {corner['corner']}, MOMP retention 0.01 -- the "
                f"nine-arm program delivers "
                f"{float(corner['program_without_the_arm_per_day']):.6f}/day. Adding the arm at "
                f"this repository's own immune-effector stroma retention of "
                f"{IMMUNE_EFFECTOR_ADHERENT_RETENTION} gives "
                f"{float(corner['program_with_the_arm_per_day']):.4f}/day, "
                f"{float(corner['multiple_of_bar']):.2f}x the bar, and the corner clears for any "
                f"stroma retention above "
                f"{float(corner['adherent_retention_threshold']):.4f}."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source="canine_onc.escape.cd47_response_ratio.the_corner_with_the_response_ratio",
                note=(
                    "Computed through program_simulation's own state kill, not asserted. The "
                    "stroma retention is the repository's existing value for an immune effector "
                    "arm, and the threshold is reported so the dependence is visible. The ADDED "
                    "clearance is the right quantity to add rather than the total: the dog's "
                    "spontaneous clearance is already embedded in the measured net growth rate "
                    "that defines the bar, so adding the total would double-count it."
                ),
            ),
            tags=("L4", "L5", "L6", "L7", "L8"),
        ),
        Claim(
            name="the_stroma_retention_of_a_phagocytic_arm_is_still_unmeasured",
            statement=(
                "What the corner turns on is how much of a macrophage's engulfment survives "
                "against a niche-held lymphoma cell. The mechanistic case for near-unity is that "
                "adherent_retention encodes CAM-DR, a resistance of apoptosis that engulfment "
                "does not use, and that PMID 34438760 measures macrophages as resident and "
                "densest in exactly this stratum. Both are arguments. No canine measurement pins "
                "the retention, and this module changes no route status."
            ),
            provenance=Provenance(
                grade=Grade.ASSUMED,
                source="canine_onc.escape.cd47_response_ratio",
                note=(
                    "Deliberately ASSUMED and load-bearing. The magnitude question is settled by "
                    "the rest of this module; this is what is left, and it is why the route is "
                    "not promoted here. Statuses are ClosureLedger's to set."
                ),
            ),
            tags=("L4", "L5", "L6", "L7", "L8", "open"),
        ),
    )
