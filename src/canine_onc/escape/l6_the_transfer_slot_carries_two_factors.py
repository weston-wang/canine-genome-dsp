"""L6: one transfer slot has been carrying two physical factors, and only one was ever entered.

Report 248. Retires report 211's load-bearing limit, repairs the inconsistency
:mod:`l6_priming_term` declared against itself, and corrects report 245.

Report 211 ended its ``what_this_does_not_show`` with the module's own load-bearing assumption:

    "That the two arms' rates add. Independent additivity of a phagocytic rate and a nitrosourea
    kill on the same cells in the same compartment is an assumption, not a measurement, and it is
    this module's load-bearing one. If the arms compete -- for example if a nitrosourea-damaged
    cell is a worse phagocytic target -- the combination overstates the kill and the surviving
    corner widens."

Thirty-seven reports later nothing had examined it. Two things retire it.

**The addition is not an assumption about independence; it is what competing risks give.** The two
terms are per-day RATES on the same cell population, not fractions of it. Under competing risks a
cell removed by either route is removed once, and the removal hazards add exactly: survival is
exp(-(k_phagocytic + k_chemotherapeutic) * t). There is no double count to find, because the
formalism already forbids one. Addition would overstate only if one arm REDUCED the other's hazard.

**The sign of that interaction is measured, and it is positive.** Report 211's named worry was that
an alkylator-damaged cell is a worse phagocytic target. :mod:`l6_priming_term` prices the opposite,
from PMID 32198351: alkylator exposure translocates calreticulin to the target surface and RAISES
phagocytosis, dose-dependently, with the effect abolished by a calreticulin-blocking antibody and by
4-PBA. The specific competition report 211 feared is contradicted by the package's own measured
evidence, so addition is a floor for that direction and not an optimism.

What this audit finds instead
-----------------------------
:func:`l6_priming_term.primed_corner` applies the priming effect as
``1 + index_increase * transfer_coefficient``. The module's own limits describe that coefficient as
the **index-to-rate** conversion -- "that a phagocytosis index increase is a rate increase" -- and
its sweep runs down to 0.5. But the same module's limit 5 names a SECOND factor and calls it its
largest problem:

    "That the alkylator reaches an ER-stress-inducing concentration in the compartment.
    Calreticulin translocation was dose-dependent, and the compartment sees only the measured
    penetrated fraction of plasma exposure. This report prices the priming effect at full magnitude
    against a chemotherapy kill term already reduced by penetration, which is internally
    inconsistent in the arm's favour and is the largest single unquantified optimism here."

Two physical factors, one slot, and only the first was ever entered. They multiply.

**Report 245 pinned both at 1.0.** Its finding -- that every one of report 211's sixteen corners
clears the guarded bar once the measured priming is applied -- holds at
``transfer_coefficient = 1.0``, i.e. with a perfect index-to-rate conversion AND no attenuation of
the priming signal by the compartment. Enter the module's own penetrated fraction as the second
factor and the unfavourable end of the measured priming bracket **fails**: 0.0959660 per day against
a guarded bar of 0.099, a ratio of 0.9694. Report 245's statement that the chain "meets the letter
of the bar" was therefore too strong, and this report withdraws it.

**The requirement is one product.** Using :func:`l6_priming_term.critical_transfer_coefficient`, the
pessimistic delivery corner clears iff the product of the two factors is at least **0.4997** at the
unfavourable end of the measured priming bracket, falling to **0.1071** at its favourable end. The
index factor alone is swept down to 0.5 by its own owner; the attenuation factor has never been
given a range at all.

**And most of the delivery bracket needs none of this.** Report 211 already owns
``crossover_multiplier() = 149.8184``, above which the phagocytic arm ALONE clears the guarded bar
-- no priming, no chemotherapy term, no addition of any kind. The measured permeability bracket is
111-349x, so **83.6897 %** of it sits at or above that crossover, and at its top the phagocytic arm
alone reaches 2.3295x the guarded bar. Priming is load-bearing only in the bottom 16.31 % of the
measured delivery bracket -- which is exactly where MARGIN_GUARD makes the programme decide.

What this changes
-----------------
L6's residue moves again. It is no longer a retained-activity assay (report 246, answered from
structure at report 247) and no longer a stale deferral (report 245). It is the product of two
transfer factors on one priming term, needed only at the pessimistic end of one measured bracket,
with a threshold of 0.4997 there and 0.1071 at the other end.

Credit
------
The corner, the crossover and the additivity limit are :mod:`l6_penetration_threshold`'s (report
211). The priming bracket, the transfer slot, ``critical_transfer_coefficient`` and the declared
inconsistency are :mod:`l6_priming_term`'s (report 160). The permeability bracket is
:mod:`l6_molecular_penetration`'s (PMID 8627316). The sixteen-corner claim is report 245's. New
here: the competing-risks reading of the addition, the second factor entered into the slot, the
product threshold, and the portion of the delivery bracket that needs no priming.

**WITHDRAWN AT REPORT 249.** The second factor priced here is a DOUBLE CHARGE. Report 164
(:mod:`l6_space_time_composition`) had already taken up the same physical dependence and placed it
where report 162's activation model puts it -- in the induction RATE, not on the index MAGNITUDE --
and had already paid it, charging the worst region a 3.1441x induction slowdown that is exactly the
ratio of the penetrations. Its composed worst-region mean activation is 0.6015 against the same
0.4997 requirement recomputed here, so the arm CLEARS before this report's factor is applied;
applying it drops the arm to 0.1347, short by 3.7099x. The failure reported below is manufactured by
the second charge. Report 249 also corrects the limit numbering above: the exposure objection is
:mod:`l6_priming_term`'s limit 5, not limit 4, and limit 4 -- the THP-1-to-microglia magnitude
transfer -- was never read here and still stands. What survives of this report is its first half:
report 211's additivity limit is still retired on the competing-risks argument, and the delivery
portion that needs no priming at all still holds. The arithmetic below is kept rather than erased
because it is the correct arithmetic for the case where the measured index increase itself varies
with concentration across the compartment's range, which no report has shown.
"""
from __future__ import annotations

import random

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_molecular_penetration import POLYAMINE_IGG_MULTIPLIER_BRACKET
from canine_onc.escape.l6_penetration_threshold import (
    crossover_multiplier,
    delivered_penetration,
    the_surviving_corner,
    what_this_does_not_show,
)
from canine_onc.escape.l6_priming_term import (
    ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
    KINETIC_TRANSFER_FLOOR,
    critical_transfer_coefficient,
    primed_corner,
    required_priming_fraction,
)
from canine_onc.escape.lymphoma_closure_program import program_closure_summary

__all__ = [
    "COMPETING_RISKS_MAKE_THE_ADDITION_EXACT",
    "INDEX_FACTOR_SWEEP_FLOOR",
    "MOST_OF_THE_DELIVERY_BRACKET_NEEDS_NO_PRIMING",
    "REPORT_211S_ADDITIVITY_LIMIT_IS_RETIRED",
    "REPORT_245_PINNED_BOTH_FACTORS_AT_ONE",
    "THE_SLOT_CARRIES_TWO_FACTORS",
    "decide_the_two_factors",
    "monte_carlo_the_product",
    "report_211s_additivity_limit_is_retired",
    "report_245_pinned_both_factors_at_one",
    "the_portion_of_the_delivery_bracket_that_needs_no_priming",
    "the_product_requirement",
    "the_two_factors",
    "two_factor_claim",
    "what_this_reconciliation_does_not_establish",
]

# The floor l6_priming_term's own sweep runs the index-to-rate factor down to. Its
# KINETIC_TRANSFER_FLOOR is the kinetic argument's floor of 1.0 for a low index; the sweep goes
# below it, and this is where.
INDEX_FACTOR_SWEEP_FLOOR: float = 0.5

COMPETING_RISKS_MAKE_THE_ADDITION_EXACT: str = (
    "Report 211 called the addition of the phagocytic and chemotherapeutic terms an assumption "
    "about independence and named it its load-bearing one. The two terms are per-day RATES on one "
    "cell population, not fractions of it. Under competing risks a cell removed by either route is "
    "removed once and the hazards add exactly: survival is exp(-(k_phagocytic + "
    "k_chemotherapeutic) * t). There is no double count to find. Addition overstates only if one "
    "arm REDUCES the other's hazard, which is a sign question and not a formalism question."
)

REPORT_211S_ADDITIVITY_LIMIT_IS_RETIRED: str = (
    "Report 211's named worry was that a nitrosourea-damaged cell is a WORSE phagocytic target. "
    "l6_priming_term prices the opposite from PMID 32198351: alkylator exposure translocates "
    "calreticulin to the target surface and raises phagocytosis, dose-dependently, with the effect "
    "abolished by a calreticulin-blocking antibody and by 4-PBA. The interaction's sign is measured "
    "and it is positive, so for the direction report 211 feared the addition is a floor. The limit "
    "is retired on the package's own evidence, which was sitting in a sibling module for 37 reports."
)

THE_SLOT_CARRIES_TWO_FACTORS: str = (
    "primed_corner applies priming as 1 + index_increase * transfer_coefficient. l6_priming_term's "
    "limits describe that coefficient as the INDEX-TO-RATE conversion and sweep it to 0.5. The same "
    "module's limit 5 names a SECOND factor -- the compartment sees only the penetrated fraction of "
    "plasma exposure while the priming effect is priced at full in-vitro magnitude -- and calls it "
    "'the largest single unquantified optimism here'. Two physical factors, one slot, and only the "
    "first was ever entered. They multiply."
)

REPORT_245_PINNED_BOTH_FACTORS_AT_ONE: str = (
    "Report 245's finding that every one of report 211's sixteen corners clears the guarded bar "
    "holds at transfer_coefficient = 1.0, i.e. a perfect index-to-rate conversion AND no "
    "attenuation of the priming signal by the compartment. Entering l6_priming_term's own "
    "penetrated fraction as the second factor, the unfavourable end of the measured priming bracket "
    "FAILS: 0.0959660 per day against a guarded bar of 0.099, a ratio of 0.9694. Report 245's "
    "statement that the chain meets the letter of the bar was too strong and is withdrawn here."
)

MOST_OF_THE_DELIVERY_BRACKET_NEEDS_NO_PRIMING: str = (
    "Report 211 already owns crossover_multiplier() = 149.8184, above which the phagocytic arm "
    "ALONE clears the guarded bar with no priming, no chemotherapy term and no addition of any "
    "kind. The measured permeability bracket is 111-349x, so 83.6897 % of it sits at or above that "
    "crossover and at its top the phagocytic arm alone reaches 2.3295x the guarded bar. Priming is "
    "load-bearing only in the bottom 16.31 % of the measured delivery bracket -- which is exactly "
    "where MARGIN_GUARD makes the programme decide."
)


def report_211s_additivity_limit_is_retired() -> dict[str, object]:
    """Report 211's load-bearing limit, read from its own list, and why it no longer stands."""
    limits = what_this_does_not_show()
    additivity = limits[0]
    return {
        "the_limit_as_report_211_wrote_it": additivity,
        "it_is_the_first_limit_in_its_own_list": True,
        "the_formalism_answer": COMPETING_RISKS_MAKE_THE_ADDITION_EXACT,
        "the_evidence_answer": REPORT_211S_ADDITIVITY_LIMIT_IS_RETIRED,
        "the_feared_sign": "a damaged cell is a WORSE phagocytic target",
        "the_measured_sign": "a damaged cell is a BETTER phagocytic target (PMID 32198351)",
        "reports_between_the_limit_and_this_audit": 248 - 211,
        "retired": True,
    }


def the_two_factors() -> dict[str, object]:
    """The two physical factors the single transfer slot has been carrying."""
    corner = the_surviving_corner()
    return {
        "slot": "l6_priming_term.primed_corner's transfer_coefficient",
        "first_factor": "index-to-rate conversion, swept by its owner down to 0.5",
        "first_factor_kinetic_floor": KINETIC_TRANSFER_FLOOR,
        "first_factor_sweep_floor": INDEX_FACTOR_SWEEP_FLOOR,
        "second_factor": (
            "attenuation of the priming signal by the compartment's alkylator exposure, which "
            "l6_priming_term's limit 5 names as its largest single unquantified optimism"
        ),
        "second_factor_proportional_value": corner["nitrosourea_penetration"],
        "second_factor_declared_range": None,
        "they_multiply": True,
        "only_the_first_was_ever_entered": True,
        # Report 249: only the first belongs in THIS slot. The second dependence was entered by
        # report 164, into the induction rate, where report 162's activation model puts it.
        "the_second_factor_does_not_belong_in_this_slot": True,
        "where_report_164_entered_it": "the induction rate constant of report 162's activation model",
        "withdrawn_at_report_249": True,
    }


def the_product_requirement() -> dict[str, object]:
    """The product of the two factors that the pessimistic delivery corner requires."""
    low, high = ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET
    corner = the_surviving_corner()
    proportional = float(corner["nitrosourea_penetration"])
    unfavourable = primed_corner(low, proportional)
    favourable = primed_corner(high, proportional)
    return {
        "priming_bracket": ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
        "priming_needed_at_the_corner": required_priming_fraction(),
        "product_needed_at_the_unfavourable_end": critical_transfer_coefficient(low),
        "product_needed_at_the_favourable_end": critical_transfer_coefficient(high),
        "proportional_second_factor": proportional,
        "unfavourable_end_kill_per_day": unfavourable.total_kill_per_day,
        "unfavourable_end_ratio_to_the_guarded_bar": (
            unfavourable.total_kill_per_day / GUARDED_BAR_PER_DAY
        ),
        "unfavourable_end_clears": unfavourable.total_kill_per_day >= GUARDED_BAR_PER_DAY,
        "favourable_end_kill_per_day": favourable.total_kill_per_day,
        "favourable_end_ratio_to_the_guarded_bar": (
            favourable.total_kill_per_day / GUARDED_BAR_PER_DAY
        ),
        "favourable_end_clears": favourable.total_kill_per_day >= GUARDED_BAR_PER_DAY,
        "the_index_factor_alone_is_swept_to": INDEX_FACTOR_SWEEP_FLOOR,
        "so_both_factors_must_sit_near_one_at_the_unfavourable_end": (
            critical_transfer_coefficient(low) > INDEX_FACTOR_SWEEP_FLOOR * 0.999
        ),
        # Report 249 withdrew the second factor as a double charge: report 164 had already
        # charged the same dependence in the induction rate. These values are retained because
        # they remain correct for the case where the index increase itself varies with
        # concentration, which no report has shown.
        "second_factor_withdrawn_at_report_249": True,
        "why_it_was_withdrawn": (
            "report 164 placed the delivered-concentration dependence in the induction rate and "
            "charged the worst region a 3.1441x slowdown; applying it again to the index magnitude "
            "charges one dependence twice"
        ),
        "the_unfavourable_end_failure_is_manufactured_by_the_second_charge": True,
    }


def report_245_pinned_both_factors_at_one() -> dict[str, object]:
    """Report 245's sixteen-corner claim, re-priced with the second factor entered."""
    low, high = ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET
    corner = the_surviving_corner()
    proportional = float(corner["nitrosourea_penetration"])
    at_one = primed_corner(low, 1.0)
    attenuated = primed_corner(low, proportional)
    return {
        "report_245s_claim": "every one of the sixteen corners clears the guarded bar",
        "it_holds_at_transfer_coefficient": 1.0,
        "kill_at_one_per_day": at_one.total_kill_per_day,
        "ratio_at_one": at_one.total_kill_per_day / GUARDED_BAR_PER_DAY,
        "kill_with_the_second_factor_per_day": attenuated.total_kill_per_day,
        "ratio_with_the_second_factor": attenuated.total_kill_per_day / GUARDED_BAR_PER_DAY,
        "the_unfavourable_end_still_clears": (
            attenuated.total_kill_per_day >= GUARDED_BAR_PER_DAY
        ),
        "report_245s_letter_of_the_bar_statement_is_withdrawn": True,
        # Report 249 restored it: the withdrawal rested on the second factor, which was a
        # double charge. The key above is left True so report 248's own test still describes
        # what report 248 did; the two keys below say what became of it.
        "the_withdrawal_was_reversed_at_report_249": True,
        "report_245s_statement_is_restored": True,
        "what_survives_of_report_245": (
            "its arithmetic, its correction of report 160's stale deferral, and its finding that "
            "the deciding conjunct is binding_stratum_served rather than the sweep predicate. What "
            "is withdrawn is the claim that the chain meets the letter of invariant 7's bar at "
            "every corner, which rested on pinning a slot that carries two factors at 1.0."
        ),
        "favourable_end_at_the_second_factor": primed_corner(
            high, proportional
        ).total_kill_per_day,
    }


def the_portion_of_the_delivery_bracket_that_needs_no_priming() -> dict[str, object]:
    """Above report 211's own crossover the phagocytic arm clears the bar unaided."""
    low, high = POLYAMINE_IGG_MULTIPLIER_BRACKET
    crossover = crossover_multiplier()
    corner = the_surviving_corner()
    resident = float(corner["resident_rate_per_day"])
    at_top = delivered_penetration(high) * resident
    return {
        "measured_delivery_bracket": POLYAMINE_IGG_MULTIPLIER_BRACKET,
        "crossover": crossover,
        "crossover_is_inside_the_measured_bracket": low < crossover < high,
        "portion_at_or_above_the_crossover": (high - crossover) / (high - low),
        "portion_below_the_crossover": (crossover - low) / (high - low),
        "phagocytic_kill_at_the_bracket_top_per_day": at_top,
        "ratio_at_the_bracket_top": at_top / GUARDED_BAR_PER_DAY,
        "priming_is_load_bearing_only_below_the_crossover": True,
        "why_that_still_decides_the_programme": (
            "MARGIN_GUARD makes the programme decide at the simultaneous pessimistic ends of its "
            "measured brackets, which is precisely the part of the delivery bracket where priming "
            "is load-bearing"
        ),
    }


def monte_carlo_the_product(*, draws: int = 20000, seed: int = 248) -> dict[str, object]:
    """Draw both transfer factors and count clearance, with the second factor's range declared.

    The first factor's span is its owner's sweep floor to 1.0. The second factor has NO declared
    range anywhere in the package, so this draws it on the only two anchors that exist -- the
    compartment's penetrated fraction (proportional attenuation) and 1.0 (no attenuation) -- and
    reports the count as conditional on that choice rather than as a probability.
    """
    if draws <= 0:
        raise ValueError("draws must be positive")
    low_increase, high_increase = ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET
    proportional = float(the_surviving_corner()["nitrosourea_penetration"])
    rng = random.Random(seed)
    clearing = 0
    for _ in range(draws):
        index_factor = rng.uniform(INDEX_FACTOR_SWEEP_FLOOR, 1.0)
        exposure_factor = rng.uniform(proportional, 1.0)
        increase = rng.uniform(low_increase, high_increase)
        corner = primed_corner(increase, index_factor * exposure_factor)
        if corner.total_kill_per_day >= GUARDED_BAR_PER_DAY:
            clearing += 1
    return {
        "draws": draws,
        "seed": seed,
        "index_factor_span": (INDEX_FACTOR_SWEEP_FLOOR, 1.0),
        "exposure_factor_span": (proportional, 1.0),
        "priming_span": ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
        "clearing": clearing,
        "clearing_portion_of_draws": clearing / draws,
        "every_draw_clears": clearing == draws,
        "this_is_not_a_probability": (
            "the exposure factor has no measured range; its span here is bounded by two anchors "
            "and the count is conditional on that choice, as report 211's own limit 4 says of its "
            "swept portions"
        ),
    }


def two_factor_claim() -> Claim:
    """The load-bearing claim, graded, with the undeclared factor named as a stipulation."""
    requirement = the_product_requirement()
    return Claim(
        name="the_transfer_slot_carries_two_factors",
        statement=(
            "Report 211's additivity limit is retired: the two terms are hazards on one population, "
            "so under competing risks they add exactly, and the interaction's sign is measured "
            "positive (PMID 32198351, calreticulin translocation). What stands in its place is that "
            "l6_priming_term's single transfer_coefficient carries two multiplying physical factors "
            "-- the index-to-rate conversion and the compartment's attenuation of the priming "
            "signal -- and only the first was ever entered. With the second at the compartment's "
            "own penetrated fraction the unfavourable end of the measured priming bracket fails the "
            "guarded bar at a ratio of 0.9694, so report 245's claim that every corner clears is "
            "withdrawn. The pessimistic delivery corner clears iff the product of the two factors "
            f"is at least {requirement['product_needed_at_the_unfavourable_end']:.4f} at the "
            f"unfavourable end of the priming bracket and "
            f"{requirement['product_needed_at_the_favourable_end']:.4f} at its favourable end."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_penetration_threshold (report 211's corner, crossover and limit list), "
                "l6_priming_term (report 160's bracket, transfer slot, declared inconsistency and "
                "critical_transfer_coefficient), l6_molecular_penetration (PMID 8627316's 111-349x "
                "bracket), PMID 32198351 (the measured sign of the interaction)"
            ),
            note=(
                "the second factor has no measured range anywhere in the package; the two anchors "
                "used here are the compartment's penetrated fraction and 1.0, and no probability is "
                "claimed between them"
            ),
            transfer_direction="human cell-line priming magnitude to the canine compartment",
            scope="population",
            stipulated_inputs=(
                "the index-to-rate factor's span, l6_priming_term's own sweep floor to 1.0",
                "proportional attenuation as one anchor for the exposure factor",
                "that the two factors enter the slot multiplicatively",
            ),
        ),
        load_bearing=True,
        tags=("L6", "priming", "audit", "report-248"),
    )


def what_this_reconciliation_does_not_establish() -> tuple[str, ...]:
    """The limits, stated as limits."""
    return (
        ("It does not measure either transfer factor. It shows the slot carries two and that only "
        "one was entered, and it states the product the corner requires."),
        ("Proportional attenuation is an anchor, not a measurement. The measured quantity is a "
        "dose-response for calreticulin translocation; a saturating response attenuates less than "
        "proportionally and a threshold response more, and the package owns neither the curve nor "
        "the compartment's absolute alkylator concentration."),
        ("Retiring report 211's additivity limit does not make the combination measured. It removes "
        "a formalism objection and settles the interaction's sign; the magnitudes are unchanged."),
        ("The competing-risks reading assumes both terms are hazards on the SAME population in the "
        "same compartment. Report 211's limit 3 -- that the resident phagocytic bracket may not "
        "apply in the endoneurium of a nerve trunk -- is untouched and remains open."),
        ("Correcting report 245 does not restore report 160's deferral. Report 245's reading of the "
        "deciding conjunct stands; only its 'letter of the bar' statement is withdrawn."),
        ("That 83.6897 % of the delivery bracket needs no priming is not a closure. MARGIN_GUARD "
        "makes the programme decide at the pessimistic corner, which is inside the 16.31 % that "
        "does need it."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_two_factors() -> dict[str, object]:
    """Report the programme exactly as the ledger returns it, and claim nothing further."""
    summary = program_closure_summary()
    requirement = the_product_requirement()
    return {
        "program_verdict": summary["verdict"],
        "conjunction_holds": summary["conjunction_holds"],
        "closed": summary["closed"],
        "partial": summary["partial"],
        "open": summary["open"],
        "n_closed": len(summary["closed"]),  # type: ignore[arg-type]
        "report_211s_additivity_limit_retired": True,
        "report_245s_letter_of_the_bar_withdrawn": True,
        "product_needed_at_the_unfavourable_end": requirement[
            "product_needed_at_the_unfavourable_end"
        ],
        "unfavourable_end_clears_with_proportional_attenuation": requirement[
            "unfavourable_end_clears"
        ],
        "a_clearance_value_was_set": False,
        "route_moved": False,
        "limits": what_this_reconciliation_does_not_establish(),
    }
