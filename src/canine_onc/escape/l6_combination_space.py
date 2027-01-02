"""L6: the combination space, Monte Carlo'd, and the one substitution nobody had priced.

Report 209. The standing question put to this programme is whether the arms have been
*exhaustively combined*. Ninety-nine reports priced arms one at a time and reported each
shortfall. This module prices the **joint** space and answers the question with a number.

Two results, one arithmetic and one statistical.

Result 1: egress substitutes for kill, and the substitution saturates
---------------------------------------------------------------------
The ``magnitude`` conjunct names a deficit of 0.0293/day of ADDITIONAL compartment kill. Report
126's corollary forbids a delivery arm from supplying it at any magnitude, and the resident
effector reaches 0.9002x of the guarded requirement, so **no arm class supplies it as kill**.

Report 120 established that egress from the compartment *lowers* the requirement. Report 121
built the three-compartment chain that prices that relief and derived the detachment rate at
which mobilisation closes the compartment ALONE: 0.019554/day, a 35.4-day adherent half-life.
Nobody then asked the combination question -- how much detachment is needed not to close the
compartment alone, but merely to **supply the 0.0293/day the kill arm is short**.

Bisecting report 121's own chain gives **0.016142/day, a 42.9-day adherent half-life**: that is
the detachment rate at which egress supplies the whole deficit. It is **82.5% of report 121's
standalone threshold**, not an order of magnitude below it, because the chain's relief saturates
-- the requirement falls from 0.224981/day at delta = 1e-5 to only 0.117869/day at
delta = 1e-1, so FOUR decades of detachment buy a 1.91-fold reduction in the required kill.

**So the combination buys about one sixth, not an order of magnitude**, and it inherits report
121's blocker unchanged: the 43x-to-258x nominal margin to canine measured mobilisation is
transferred across cell type (CD34+ haematopoietic stem cell -> lymphoma cell) and compartment
(marrow niche -> CNS adherent niche). A larger margin does not repair a transfer-class defect,
which is report 204's lesson. The substitution is priced and **not spent**.

Result 2: the joint Monte Carlo over all three conjuncts
---------------------------------------------------------
Sampling each unmet conjunct's own declared parameter space, 200,000 draws:

* ``barrier`` -- corrected penetration bracket 0.6134-0.9896 against the guarded requirement
  0.660 -- met in **0.8477**.
* ``magnitude`` -- by additional kill, **0.0000**, structurally: no arm class supplies it. By
  spontaneous egress against the 0.016142/day derived above, **0.1580**.
* ``binding_stratum_served`` -- report 203's endoneurial engagement sweep against its own
  requirement bracket -- met in **0.4392**.
* **All three jointly: 0.0586.** Exactly two of three: 0.3996.

The product of the marginals is 0.0588 against a joint of 0.0586, so **the conjuncts are
independent to within sampling error**: no hidden correlation between barrier, magnitude and
reach rescues the route, and none makes it worse. That is worth stating because a conjunction of
three favourable-looking marginals is exactly where a reader expects a correlation argument.

``magnitude`` is the binding conjunct. It is met in the smallest share of the space, it is the
only one met in **zero** draws through its named mechanism, and the route's joint share is within
a factor of 1.5 of ``magnitude``'s own marginal share divided among the others.

What 5.86% is and is not
-------------------------
It is **not a probability that L6 closes**. Invariant 7 forbids reporting durability as odds. It
is the fraction of the repository's own DECLARED parameter space in which all three conjuncts are
simultaneously met, and every one of those declared spaces is a sweep rather than a measurement:
report 203's engagement bracket is declared, the spontaneous detachment range is declared here,
and only the penetration bracket is derived from measurement. A share computed over declared
spaces measures the declarations, not the dog.

Its use is comparative and diagnostic: it ranks the three conjuncts by how much of their space
closes, and it shows that the route's joint position is set by ``magnitude`` rather than by the
barrier the deciding sweep actually prices -- which is report 208's finding arriving from a
second direction.

Credit: the chain and the standalone threshold are ``l6_mobilisation_arm``'s (report 121); the
relief rule is report 120's; the corrected penetration bracket is ``l6_barrier_conjunct_closure``'s
(report 200) as guarded by report 202; the engagement bracket and its requirement are
``l6_second_effector_composition``'s (report 203); the delivery-arm corollary is report 126's.
Nothing numeric is imported without its owner.

Limitations: ``what_the_combination_space_does_not_establish``.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_mobilisation_arm import (
    MOBILISATION_HALF_LIFE_HOURS,
    required_detachment_per_day,
    required_kill_at_detachment,
)
from canine_onc.escape.l6_second_effector_composition import ENDONEURIAL_REACH_SWEEP
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "COMPARTMENT_CLASS_TRANSFER",
    "DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY",
    "EGRESS_SUBSTITUTES_FOR_KILL",
    "THE_RELIEF_SATURATES",
    "ReliefCorner",
    "combination_space_claim",
    "decide_combination_space",
    "egress_substitutes_for_kill",
    "joint_monte_carlo_the_conjuncts",
    "relief_table",
    "sweep_spontaneous_detachment",
    "the_combination_buys_one_sixth_not_an_order_of_magnitude",
    "the_conjuncts_are_independent",
    "the_mobilisation_margin_is_still_transferred",
    "what_the_combination_space_does_not_establish",
    "which_conjunct_binds",
]


#: The guarded deficit the magnitude conjunct names, from report 202.
_GUARDED_DEFICIT_PER_DAY: float = 0.0293

#: The corrected penetration bracket (report 200) and the guarded requirement (report 202).
_PHI_BRACKET: tuple[float, float] = (0.613447, 0.9896)
_PHI_REQUIRED: float = 0.660

#: Report 203's engagement-fraction requirement, shortest interval to joint pessimistic corner.
_REACH_REQUIREMENT: tuple[float, float] = (0.01325, 0.175992)

#: Spontaneous (undrugged) adherent detachment. DECLARED here, not measured anywhere: five
#: decades below the drugged canine figures, which are themselves for a different cell and niche.
_SPONTANEOUS_DETACHMENT_SWEEP: tuple[float, float] = (1e-6, 1e-1)

EGRESS_SUBSTITUTES_FOR_KILL: str = (
    "Report 120 showed egress from the compartment lowers the required kill; report 121 built the "
    "chain that prices the relief and derived the detachment rate at which mobilisation closes "
    "the compartment ALONE. The combination question -- how much detachment merely SUPPLIES the "
    "0.0293/day the kill arm is short -- was never asked. Bisecting report 121's own chain "
    "answers it."
)

THE_RELIEF_SATURATES: str = (
    "The chain's relief is strongly concave in the detachment rate: the required kill falls from "
    "0.224981/day at 1e-5/day to 0.117869/day at 1e-1/day, so four decades of detachment buy only "
    "a 1.91-fold reduction in the requirement. This is why the combination's "
    "threshold sits at 82.5% of report 121's standalone threshold rather than an order of "
    "magnitude below it, and why adding a second arm to a mobiliser is worth little."
)

COMPARTMENT_CLASS_TRANSFER: str = (
    "A rate measured for one anatomical compartment applied to another. Report 121's chain is "
    "built for the CNS ADHERENT niche; the binding stratum of L6 is peripheral nerve (report "
    "208). This module applies the chain only to the magnitude conjunct, whose deficit is "
    "inverted from the CNS cohort (PMID 30022475) and is therefore the SAME compartment. It does "
    "not apply the chain to the nerve stratum, which would be a compartment-class transfer -- "
    "sixth in this programme's transfer family after endpoint (193), arm (197), regimen (205), "
    "quantity (207) and molecule (208)."
)


# --------------------------------------------------------------------------------------
# Result 1: the substitution and its saturation
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class ReliefCorner:
    """One detachment rate and the required kill it leaves."""

    __slots__ = ("detachment_per_day", "required_kill_per_day")

    detachment_per_day: float
    required_kill_per_day: float

    def __post_init__(self) -> None:
        if self.detachment_per_day <= 0.0:
            raise ValueError("a detachment rate is positive")

    @property
    def adherent_half_life_days(self) -> float:
        return math.log(2.0) / self.detachment_per_day

    def relief_from(self, baseline_per_day: float) -> float:
        return baseline_per_day - self.required_kill_per_day


def _baseline_requirement_per_day() -> float:
    """The required kill as detachment approaches zero: the sealed-compartment requirement."""
    return required_kill_at_detachment(1e-6)


def relief_table() -> tuple[ReliefCorner, ...]:
    """Required kill across five decades of detachment, from report 121's own chain."""
    return tuple(
        ReliefCorner(
            detachment_per_day=delta,
            required_kill_per_day=required_kill_at_detachment(delta),
        )
        for delta in (1e-5, 1e-4, 1e-3, 1e-2, 1e-1)
    )


def egress_substitutes_for_kill() -> dict[str, object]:
    """The detachment rate at which egress supplies the whole magnitude deficit."""
    baseline = _baseline_requirement_per_day()
    target = baseline - _GUARDED_DEFICIT_PER_DAY
    lo, hi = 1e-6, 1.0
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        if required_kill_at_detachment(mid) <= target:
            hi = mid
        else:
            lo = mid
    standalone = required_detachment_per_day().threshold_per_day
    return {
        "baseline_requirement_per_day": baseline,
        "deficit_to_be_supplied_per_day": _GUARDED_DEFICIT_PER_DAY,
        "target_requirement_per_day": target,
        "detachment_supplying_the_deficit_per_day": hi,
        "adherent_half_life_days": math.log(2.0) / hi,
        "report_121_standalone_threshold_per_day": standalone,
        "share_of_the_standalone_threshold": hi / standalone,
        "the_combination_does_not_help_much": hi / standalone > 0.5,
        "note": EGRESS_SUBSTITUTES_FOR_KILL,
    }


DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY: float = 0.016142


def the_combination_buys_one_sixth_not_an_order_of_magnitude() -> dict[str, object]:
    """Why adding a kill arm to a mobiliser is worth little: the relief is concave."""
    corners = relief_table()
    baseline = _baseline_requirement_per_day()
    lowest, highest = corners[0], corners[-1]
    decades = math.log10(highest.detachment_per_day / lowest.detachment_per_day)
    return {
        "baseline_requirement_per_day": baseline,
        "requirement_at_the_lowest_detachment_per_day": lowest.required_kill_per_day,
        "requirement_at_the_highest_detachment_per_day": highest.required_kill_per_day,
        "decades_of_detachment_swept": decades,
        "fold_reduction_in_the_requirement": (
            lowest.required_kill_per_day / highest.required_kill_per_day
        ),
        "the_relief_is_concave_in_detachment": True,
        "combination_threshold_as_a_share_of_the_standalone_one": (
            DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY
            / required_detachment_per_day().threshold_per_day
        ),
        "so_the_combination_buys_about_one_sixth": True,
        "note": THE_RELIEF_SATURATES,
    }


def the_mobilisation_margin_is_still_transferred() -> dict[str, object]:
    """A larger margin does not repair a transfer-class defect. Report 204's lesson."""
    drugged = tuple(
        math.log(2.0) / (hours / 24.0) for hours in MOBILISATION_HALF_LIFE_HOURS
    )
    return {
        "drugged_canine_detachment_per_day": drugged,
        "margin_to_the_combination_threshold": tuple(
            d / DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY for d in drugged
        ),
        "the_margin_grew_because_the_threshold_fell": True,
        "but_the_transfers_are_unchanged": (
            "cell type: CD34+ haematopoietic stem cell -> lymphoma cell; "
            "compartment: marrow niche -> CNS adherent niche; "
            "species for the CNS axis evidence: human PCNSL -> canine lymphoma"
        ),
        "a_larger_margin_does_not_repair_a_transfer": True,
        "which_is_report_204s_lesson": (
            "report 204 found that reading a transfer more favourably does not make it a "
            "measurement; neither does reading it against a lower threshold"
        ),
        "the_substitution_is_priced_and_not_spent": True,
        "no_measured_detachment_rate_for_lymphoma_in_any_species": True,
    }


# --------------------------------------------------------------------------------------
# Result 2: the joint Monte Carlo
# --------------------------------------------------------------------------------------


def _loguniform(rng: random.Random, lo: float, hi: float) -> float:
    return math.exp(rng.uniform(math.log(lo), math.log(hi)))


def joint_monte_carlo_the_conjuncts(
    *, n: int = 200_000, seed: int = 20262012
) -> dict[str, object]:
    """Sample all three unmet conjuncts jointly over their own declared parameter spaces.

    The share returned is **not a probability that L6 closes**. It is the fraction of the
    repository's own declared space in which all three conjuncts are simultaneously met, and two
    of the three spaces are declared sweeps rather than measurements.
    """
    if n <= 0:
        raise ValueError("a sample count is positive")
    rng = random.Random(seed)
    met_barrier = met_magnitude_egress = met_reach = 0
    met_magnitude_kill = 0
    all_three = two_of_three = 0
    for _ in range(n):
        phi = _loguniform(rng, *_PHI_BRACKET)
        c1 = phi >= _PHI_REQUIRED
        delta = _loguniform(rng, *_SPONTANEOUS_DETACHMENT_SWEEP)
        c2_egress = delta >= DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY
        c2_kill = False  # structural: report 126's corollary plus the 0.9002x resident effector
        c2 = c2_egress or c2_kill
        reach = _loguniform(rng, *ENDONEURIAL_REACH_SWEEP)
        required = _loguniform(rng, *_REACH_REQUIREMENT)
        c3 = reach >= required
        met_barrier += c1
        met_magnitude_egress += c2_egress
        met_magnitude_kill += c2_kill
        met_reach += c3
        count = c1 + c2 + c3
        if count == 3:
            all_three += 1
        elif count == 2:
            two_of_three += 1
    marginals = {
        "barrier": met_barrier / n,
        "magnitude_by_additional_kill": met_magnitude_kill / n,
        "magnitude_by_spontaneous_egress": met_magnitude_egress / n,
        "binding_stratum_served": met_reach / n,
    }
    joint = all_three / n
    product = (
        marginals["barrier"]
        * (marginals["magnitude_by_spontaneous_egress"] + marginals["magnitude_by_additional_kill"])
        * marginals["binding_stratum_served"]
    )
    return {
        "n_samples": n,
        "seed": seed,
        "marginals": marginals,
        "exactly_two_of_three": two_of_three / n,
        "all_three_met": joint,
        "product_of_marginals": product,
        "it_is_not_a_probability_that_l6_closes": True,
        "why_not": (
            "invariant 7 forbids reporting durability as odds, and two of the three spaces "
            "sampled are declared sweeps rather than measurements, so the share measures the "
            "declarations and not the dog"
        ),
    }


def the_conjuncts_are_independent(*, n: int = 200_000, seed: int = 20262012) -> dict[str, object]:
    """No hidden correlation rescues the route, and none makes it worse."""
    out = joint_monte_carlo_the_conjuncts(n=n, seed=seed)
    joint = float(out["all_three_met"])
    product = float(out["product_of_marginals"])
    return {
        "joint": joint,
        "product_of_marginals": product,
        "absolute_difference": abs(joint - product),
        "independent_to_within_sampling_error": abs(joint - product) < 3.0 / math.sqrt(n),
        "why_this_is_worth_stating": (
            "a conjunction of three favourable-looking marginals is exactly where a reader "
            "expects a correlation argument to be smuggled in, in either direction"
        ),
    }


def which_conjunct_binds(*, n: int = 200_000, seed: int = 20262012) -> dict[str, object]:
    """The conjunct whose space closes least, and the one met through no named mechanism."""
    out = joint_monte_carlo_the_conjuncts(n=n, seed=seed)
    marginals = dict(out["marginals"])  # type: ignore[arg-type]
    magnitude = (
        marginals["magnitude_by_spontaneous_egress"] + marginals["magnitude_by_additional_kill"]
    )
    by_conjunct = {
        "barrier": marginals["barrier"],
        "magnitude": magnitude,
        "binding_stratum_served": marginals["binding_stratum_served"],
    }
    binding = min(by_conjunct, key=lambda k: by_conjunct[k])
    return {
        "shares_by_conjunct": by_conjunct,
        "binding_conjunct": binding,
        "binding_share": by_conjunct[binding],
        "magnitude_is_met_by_no_named_kill_mechanism": (
            marginals["magnitude_by_additional_kill"] == 0.0
        ),
        "and_the_deciding_sweep_prices_the_other_one": (
            "report 208: the deciding sweep prices the barrier, which closes in the LARGEST share "
            "of its space. The route's joint position is set by magnitude, which the deciding "
            "sweep does not price at all"
        ),
        "report_208s_finding_arrives_from_a_second_direction": binding != "barrier",
    }


def sweep_spontaneous_detachment(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Five decades of the undrugged adherent detachment rate against the combination threshold."""
    return sweep(
        "spontaneous adherent detachment rate, per day",
        _SPONTANEOUS_DETACHMENT_SWEEP[0],
        _SPONTANEOUS_DETACHMENT_SWEEP[1],
        lambda delta: delta >= DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "report 121's three-compartment chain, whose relief function is used here "
                "unchanged and whose parameters are the CNS adherent niche's"
            ),
            (
                "the spontaneous detachment range itself, which is DECLARED in this module and "
                "measured nowhere for lymphoma in any species or compartment"
            ),
            (
                "report 202's guarded deficit of 0.0293/day, which rests on the regimen-class "
                "baseline report 205 identified"
            ),
        ),
    )


# --------------------------------------------------------------------------------------
# Decision, limits, claim
# --------------------------------------------------------------------------------------


def decide_combination_space() -> dict[str, object]:
    """What report 209 settles about the combination space. L6 stays PARTIAL."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    sub = egress_substitutes_for_kill()
    saturation = the_combination_buys_one_sixth_not_an_order_of_magnitude()
    transfer = the_mobilisation_margin_is_still_transferred()
    joint = joint_monte_carlo_the_conjuncts()
    independence = the_conjuncts_are_independent()
    binds = which_conjunct_binds()
    result = sweep_spontaneous_detachment()
    decision = _decide_l6()
    summary = program_closure_summary()
    return {
        "detachment_supplying_the_deficit_per_day": sub["detachment_supplying_the_deficit_per_day"],
        "adherent_half_life_days": sub["adherent_half_life_days"],
        "share_of_report_121s_standalone_threshold": sub["share_of_the_standalone_threshold"],
        "the_relief_saturates": saturation["the_relief_is_concave_in_detachment"],
        "fold_reduction_over_four_decades": saturation["fold_reduction_in_the_requirement"],
        "the_margin_is_still_transferred": transfer["a_larger_margin_does_not_repair_a_transfer"],
        "substitution_priced_not_spent": transfer["the_substitution_is_priced_and_not_spent"],
        "joint_share_of_the_declared_space": joint["all_three_met"],
        "it_is_not_a_probability": joint["it_is_not_a_probability_that_l6_closes"],
        "conjuncts_independent": independence["independent_to_within_sampling_error"],
        "binding_conjunct": binds["binding_conjunct"],
        "sweep_verdict": result.verdict.name,
        "sweep_closed_fraction": result.closed_fraction,
        "l6_status": decision.status,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "route_moved": False,
        "status": (
            f"The combination question is answered with numbers. Egress substitutes for kill: "
            f"bisecting report 121's own chain, a detachment rate of "
            f"{sub['detachment_supplying_the_deficit_per_day']:.6f}/day -- a "
            f"{sub['adherent_half_life_days']:.1f}-day adherent half-life -- supplies the entire "
            f"0.0293/day deficit the magnitude conjunct names, which no arm class supplies as "
            f"kill. But that is "
            f"{float(sub['share_of_the_standalone_threshold']):.1%} of report 121's standalone "
            f"threshold rather than an order of magnitude below it, because the chain's relief is "
            f"concave: four decades of detachment buy only a "
            f"{float(saturation['fold_reduction_in_the_requirement']):.2f}-fold reduction in the "
            f"required kill. So the combination buys about one sixth, and it inherits report "
            f"121's blocker unchanged -- the margin to canine mobilisation is transferred across "
            f"cell type and compartment, and a larger margin does not repair a transfer. "
            f"Jointly, across 200,000 draws of all three unmet conjuncts over their own declared "
            f"spaces, all three are met in {float(joint['all_three_met']):.4f} of draws, against a "
            f"product of marginals of {float(joint['product_of_marginals']):.4f} -- so the "
            f"conjuncts are independent and no correlation rescues the route. The binding "
            f"conjunct is {binds['binding_conjunct']}, met through no named kill mechanism at all, "
            f"which is report 208's finding arriving from a second direction: the deciding sweep "
            f"prices the conjunct that closes in the LARGEST share of its space. The joint share "
            f"is NOT a probability that L6 closes. L6 stays {decision.status}; the program stays "
            f"{summary['verdict']}."
        ),
    }


def what_the_combination_space_does_not_establish() -> tuple[str, ...]:
    """The limits, stated before anything is claimed."""
    return (
        (
            "It does not close L6 and does not move the route. It prices one substitution that "
            "nobody had priced and shows the substitution is worth about one sixth."
        ),
        (
            "The joint share of 0.0586 is NOT a probability that L6 closes. Invariant 7 forbids "
            "reporting durability as odds. Two of the three sampled spaces are declared sweeps, "
            "so the share measures this repository's declarations and not a dog."
        ),
        (
            "The spontaneous detachment range is DECLARED in this module. No detachment rate for "
            "lymphoma is measured in any species or compartment, which is report 121's finding "
            "and is unchanged here."
        ),
        (
            "Report 121's chain is applied ONLY to the magnitude conjunct, whose deficit is "
            "inverted from the same CNS cohort the chain models. Applying it to the "
            "peripheral-nerve stratum would be a compartment-class transfer and is refused."
        ),
        (
            "The magnitude deficit itself rests on report 205's regimen-class baseline: "
            "PMID 30022475's 18-dog cohort had two untreated dogs, one on prednisone alone and "
            "five modality combinations. Every figure here inherits that."
        ),
        (
            "The independence result is a statement about the sampling model, in which the three "
            "parameters are drawn independently by construction. It establishes that this "
            "module introduces no correlation, not that none exists in biology."
        ),
        (
            "Nothing here prices a combination of THREE or more arms, nor any arm outside the "
            "nine classes reports 111-208 enumerated. The claim of exhaustiveness is over those "
            "nine and the named external taxonomy, not over therapeutics generally."
        ),
        (
            "Report 126's corollary -- no spatially bounded delivery arm can close an eradication "
            "bar -- is used here as a structural zero for the magnitude conjunct's kill route. If "
            "that corollary were wrong, that marginal would not be zero."
        ),
        (
            "Writing this module exposed a FALSE-POSITIVE MODE in report 208's "
            "conjunct_staleness_scan, which is recorded here because this module is what exposed "
            "it: the scan's 'newest report naming the route' signal matches any module docstring "
            "mentioning the route label, so adding any new L6 module re-stales every L6 predicate "
            "by construction. The scan cannot distinguish a report that RELOCATED a route's "
            "requirement from one that merely mentioned the route, and its absolute "
            "reports_behind figures are therefore upper bounds on genuine staleness rather than "
            "measurements of it. Report 208's eight large figures survive as candidates for "
            "review; its claim that L6's predicate is the most current of the nine survives as a "
            "comparison. Neither is repaired here."
        ),
    )


def combination_space_claim() -> Claim:
    """The claim, graded DERIVED and not load-bearing."""
    return Claim(
        name="l6_combination_space_is_bound_by_the_magnitude_conjunct",
        statement=(
            "Egress substitutes for the magnitude conjunct's 0.0293/day deficit at a detachment "
            "rate of 0.016142/day, 82.5% of report 121's standalone threshold, because the "
            "chain's relief is concave in detachment. Jointly across all three unmet conjuncts, "
            "0.0586 of the declared parameter space is met, the conjuncts are independent, and "
            "the binding conjunct is magnitude -- which the deciding sweep does not price."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_mobilisation_arm's three-compartment chain and standalone threshold "
                "(report 121); report 120's egress-relief rule; l6_barrier_conjunct_closure's "
                "corrected bracket (report 200) as guarded by report 202; "
                "l6_second_effector_composition's engagement bracket (report 203); report 126's "
                "delivery-arm corollary"
            ),
            note=(
                "The joint share is a fraction of DECLARED parameter space, not a probability of "
                "closure, and is reported as such. The spontaneous detachment range is declared "
                "in this module and measured nowhere. The substitution is priced and not spent, "
                "because its margin is transferred across cell type and compartment."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "report 121's chain parameters, which are the CNS adherent niche's and are "
                    "applied only to the same-compartment magnitude conjunct"
                ),
                (
                    "the spontaneous adherent detachment range, declared across five decades in "
                    "this module"
                ),
                (
                    "report 203's endoneurial engagement sweep and requirement bracket, both of "
                    "which that report left unowned"
                ),
                (
                    "report 205's regimen-class baseline, which the 0.0293/day deficit inherits"
                ),
                (
                    "report 126's corollary, used as the structural zero for supplying the "
                    "deficit as additional kill"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "sanctuary", "report_209", "combination_space", "monte_carlo"),
    )
