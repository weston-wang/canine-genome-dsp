"""L6: the deciding sweep measures a quantity that cannot change the CNS verdict.

Ninety-five reports have refined L6's CNS penetration arithmetic. This module shows that the
quantity those reports refined is **non-binding** in the compartment the deciding sweep uses,
and that the route's two unmet conjuncts are both stated about that compartment.

**Finding 1 -- the magnitude conjunct's anchor is a regimen-class transfer.**

``cns_cohort_inversion`` inverts a canine CNS-lymphoma cohort median into an achieved compartment
kill rate, and the magnitude conjunct demands the shortfall between that rate and the guarded
bar. The cohort (PMID 30022475) is a seven-institution retrospective of eighteen dogs in which
**two received no treatment at all** and one received prednisone alone, spread across five
different modality combinations -- chemotherapy, radiotherapy, surgical decompression and
pairings of them -- and whose authors state that further studies are needed to elucidate the
importance of specific treatment modalities. Inverting its median yields the achieved kill of
*that mixture*, not of the program's modelled regimen. **New defect form: a regimen-class
transfer** -- a performance figure measured under one regimen imported as the requirement for
another. It sits beside report 197's arm-class transfer and report 193's endpoint-class error.

**Finding 2 -- two estimators of one quantity, used as two independent conjuncts.**

The barrier conjunct and the magnitude conjunct are both about the compartment kill L6's regimen
achieves, estimated two different ways: mass balance from the penetration bracket and the
nitrosourea's own systemic rate, against inversion of the cohort median. They disagree, and in
the direction the cohort's composition predicts -- the modelled single agent outperforms a
mixture containing untreated animals. Neither estimate is wrong for the question it answers;
what is wrong is treating them as two requirements rather than two readings of one.

**Finding 3 -- the deciding sweep is non-binding (the headline).**

Enumerating every arm in ``program_simulation.ARM_TABLE`` by its CNS compartment kill
(``cns_access * kill_per_day``) against the margin-guarded bar shows that one arm clears it, and
that arm is MOMP-independent and not defeated by chemotherapy resistance. Its figure is already
the pessimistic floor of its own bracket (``report 041 transfer, bracket FLOOR``). With it
admitted, the nitrosourea's penetration can be set to **zero** and the CNS compartment still
clears the guarded bar. No value of the quantity the deciding sweep varies changes the CNS
verdict.

Admitting it is the program's own move, not a new one: report 203 established that a circulating
cellular effector has no geometry and is therefore exempt from report 126's corollary
``L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM``, and report 197's own correction relies on the same
exemption.

**Finding 4 -- L6's named mechanism is disjoint from L4's admissible set.**

``l4_conjunction_pricing`` prices L4 only on arms that are MOMP-independent and not defeated by
antigen loss, because apoptosis resistance is live in the same universe and MOMP-dependence is
not safe to assume. L6's named two-agent mechanism is a nitrosourea plus a glucocorticoid, and
the arm table marks **both** MOMP-dependent and both defeated by chemotherapy resistance. The
intersection of L6's mechanism with L4's admissible set is empty. So closing L6 by stacking
those two arms would make L6's closure rest on an assumption L4's closure explicitly refuses,
and the two could not describe the same animal. This is why L6 cannot be closed by adding
chemotherapy arms, and it is the same reason report 203 went looking for a MOMP-independent
cellular effector.

**What this does NOT do: it does not close L6.**

Reports 120, 126, 133 and 180 put L6's binding sub-compartment in **peripheral nerve**, not the
CNS, and report 120's rule is that the least accessible sub-population sets the requirement. An
arm's ``cns_access`` says nothing about its endoneurial reach: report 203 had to price that
separately and left the reach fraction **unowned**. So this module relocates L6's openness
rather than discharging it. The honest statement is that the route's remaining openness lives
entirely in the peripheral-nerve stratum, and that report 180's finding -- that ``_decide_l6``
decides on a CNS sweep while the route's own analysis binds elsewhere -- has never been fixed
and is now shown to have cost ninety-five reports of work on a non-binding quantity.

Sources credited: the arm table and its flags are ``program_simulation``'s (report 041 for the
tandem effector's floor, report 037 for the glucocorticoid allocation, report 042 for the
nitrosourea's CNS phi); the corrected penetration bracket is report 200's via
``l6_measured_population``; the cohort inversion and its anchor are ``cns_kinetics``'s (PMID
30022475); the delivery-arm exemption for a circulating cellular effector is report 203's; the
MOMP-independence predicate is ``l4_conjunction_pricing``'s.

Limitations: the tandem effector's unit CNS access is a modelled transfer, not a canine
measurement, and this module does not improve it -- it only shows that the quantity the deciding
sweep varies is dominated by it. Nothing here owns an endoneurial reach fraction, which is what
would actually move the route. Nothing here closes L6.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.l6_measured_population import (
    _nitrosourea_kill_per_day,
    corrected_phi_bracket,
)
from canine_onc.escape.lymphoma_closure_program import MARGIN_GUARD
from canine_onc.escape.robustness import RobustnessResult, sweep

# --------------------------------------------------------------------------------------
# The cohort the magnitude conjunct is anchored to
# --------------------------------------------------------------------------------------

COHORT_COMPOSITION_30022475 = (
    "PMID 30022475, a seven-institution retrospective of eighteen dogs with CNS lymphoma "
    "(2001-2015). Fifteen of eighteen received specific treatment other than prednisone, spread "
    "across five modality combinations: chemotherapy with radiotherapy after surgical "
    "decompression, chemotherapy alone, radiotherapy after surgical decompression, chemotherapy "
    "after surgical decompression, and radiotherapy with chemotherapy. ONE dog received "
    "prednisone alone and TWO received no treatment at all. Median survival 171 days, range 1 to "
    "1942. The authors state that further studies are needed to elucidate the importance of "
    "specific treatment modalities."
)

REGIMEN_CLASS_TRANSFER = (
    "A performance figure measured under one regimen, imported as the requirement for another. "
    "Inverting a mixed cohort's median -- a mixture that includes untreated animals -- yields "
    "the achieved kill of that mixture. Using it as the program's modelled regimen's deficit "
    "transfers across regimen class. Beside report 197's arm-class transfer (a figure measured "
    "for one agent applied to another in the same class) and report 193's endpoint-class error "
    "(a figure measured against one endpoint read against another)."
)


def guarded_bar_per_day() -> float:
    """The margin-guarded growth bar L6 has been judged against since report 202."""
    return LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)


# --------------------------------------------------------------------------------------
# The arm enumeration
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class ArmCompartmentKill:
    """One arm's CNS compartment kill, with the two flags that decide admissibility."""

    __slots__ = (
        "cns_access",
        "defeated_by_chemo_resistance",
        "momp_dependent",
        "name",
        "systemic_kill_per_day",
    )

    name: str
    systemic_kill_per_day: float
    cns_access: float
    momp_dependent: bool
    defeated_by_chemo_resistance: bool

    def __post_init__(self) -> None:
        if not 0.0 <= self.cns_access <= 1.0:
            raise ValueError("an access fraction must lie in [0, 1]")
        if self.systemic_kill_per_day <= 0.0:
            raise ValueError("a systemic kill rate must be positive")

    @property
    def compartment_kill_per_day(self) -> float:
        return self.cns_access * self.systemic_kill_per_day

    @property
    def clears_the_guarded_bar(self) -> bool:
        return self.compartment_kill_per_day >= guarded_bar_per_day()

    @property
    def admissible_where_apoptosis_resistance_is_live(self) -> bool:
        """The predicate ``l4_conjunction_pricing`` uses to choose arms for L4."""
        return (not self.momp_dependent) and (not self.defeated_by_chemo_resistance)


def cns_compartment_kill_table() -> tuple[ArmCompartmentKill, ...]:
    """Every arm in the program's table, by CNS compartment kill. Read, never retyped."""
    from canine_onc.escape.program_simulation import ARM_TABLE

    return tuple(
        ArmCompartmentKill(
            name=arm.name,
            systemic_kill_per_day=float(arm.kill_per_day),
            cns_access=float(arm.cns_access),
            momp_dependent=bool(arm.momp_dependent),
            defeated_by_chemo_resistance=bool(arm.defeated_by_chemo_resistance),
        )
        for arm in ARM_TABLE
    )


def _arms_that_clear_and_are_admissible() -> tuple[ArmCompartmentKill, ...]:
    return tuple(
        a
        for a in cns_compartment_kill_table()
        if a.clears_the_guarded_bar and a.admissible_where_apoptosis_resistance_is_live
    )


# --------------------------------------------------------------------------------------
# The findings
# --------------------------------------------------------------------------------------


def the_magnitude_anchor_is_a_regimen_class_transfer() -> dict[str, object]:
    """Finding 1: the cohort the magnitude conjunct inverts is not on the modelled regimen."""
    from canine_onc.escape.lymphoma_closure_program import cns_cohort_inversion

    median, longest = cns_cohort_inversion()
    return {
        "cohort": COHORT_COMPOSITION_30022475,
        "n_dogs": 18,
        "n_untreated": 2,
        "n_prednisone_alone": 1,
        "n_modality_combinations": 5,
        "inverted_kill_per_day": median.kill_per_day,
        "inverted_from_median_days": median.median_days,
        "longest_survivor_inverted_kill_per_day": longest.kill_per_day,
        "the_cohort_is_not_on_the_modelled_regimen": True,
        "defect_form": REGIMEN_CLASS_TRANSFER,
        "why_it_matters": (
            "a median that averages over untreated animals and five modality combinations "
            "measures the mixture's achieved kill. Demanding that the program's regimen make up "
            "the shortfall between THAT rate and the bar prices the program's requirement "
            "against another regimen's performance."
        ),
        "what_it_does_not_mean": (
            "the cohort is not useless. It is the route's only canine anchor, and report 034's "
            "refutation rule still applies to it -- but only for the regimen those dogs "
            "received. Report 201 established that a finite median ON THE MODELLED REGIMEN "
            "would refute L6; this cohort is not that, so it does not trigger the refutation."
        ),
    }


def the_two_estimators_disagree() -> dict[str, object]:
    """Finding 2: mass balance and cohort inversion estimate one quantity and differ."""
    from canine_onc.escape.lymphoma_closure_program import cns_cohort_inversion

    median, longest = cns_cohort_inversion()
    phi_lo, phi_hi = corrected_phi_bracket()
    rate = _nitrosourea_kill_per_day()
    mass_balance_pessimistic = phi_lo * rate
    return {
        "the_quantity": "the compartment kill rate L6's regimen achieves",
        "estimator_a": "mass balance: the corrected penetration bracket times the arm's own rate",
        "estimator_a_pessimistic_per_day": mass_balance_pessimistic,
        "estimator_a_optimistic_per_day": phi_hi * rate,
        "estimator_b": "inversion of the cohort median",
        "estimator_b_per_day": median.kill_per_day,
        "estimator_b_longest_survivor_per_day": longest.kill_per_day,
        "relative_disagreement": (
            mass_balance_pessimistic / median.kill_per_day - 1.0
        ),
        "the_modelled_agent_outperforms_the_mixture": (
            mass_balance_pessimistic > median.kill_per_day
        ),
        "which_is_what_the_cohorts_composition_predicts": True,
        "the_conjunction_treats_them_as_two_requirements": True,
        "but_they_are_two_readings_of_one_quantity": True,
        "neither_is_wrong_for_its_own_question": (
            "mass balance answers 'what does the modelled regimen deliver', inversion answers "
            "'what did that cohort achieve'. Only the pairing is wrong."
        ),
    }


def the_deciding_sweep_is_non_binding() -> dict[str, object]:
    """Finding 3, the headline: no value of the swept quantity changes the CNS verdict."""
    bar = guarded_bar_per_day()
    clearing = _arms_that_clear_and_are_admissible()
    best = max((a.compartment_kill_per_day for a in clearing), default=0.0)
    phi_lo, phi_hi = corrected_phi_bracket()
    rate = _nitrosourea_kill_per_day()
    return {
        "guarded_bar_per_day": bar,
        "n_arms_in_the_table": len(cns_compartment_kill_table()),
        "arms_clearing_the_bar_and_admissible": tuple(a.name for a in clearing),
        "best_admissible_compartment_kill_per_day": best,
        "best_as_a_multiple_of_the_bar": (best / bar) if bar else 0.0,
        "that_figure_is_already_a_pessimistic_floor": (
            "the tandem effector's rate is recorded in the arm table as 'report 041 transfer, "
            "bracket FLOOR (pessimistic)', so it is not an optimistic reading"
        ),
        "the_swept_quantity": "the nitrosourea's CNS penetration fraction",
        "swept_over": (phi_lo, phi_hi),
        "its_compartment_kill_spans_per_day": (phi_lo * rate, phi_hi * rate),
        "with_the_admissible_arm_and_phi_set_to_zero": best,
        "still_clears_the_guarded_bar": best >= bar,
        "so_the_sweep_is_non_binding": best >= bar,
        "why_the_arm_is_admissible_here": (
            "report 203 established that a circulating cellular effector has no geometry and is "
            "therefore exempt from report 126's corollary L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM; "
            "report 197's own correction relies on the same exemption. Admitting it is the "
            "program's move, not a new one."
        ),
        "what_this_costs": (
            "every report from 105 to 204 that refined the CNS penetration arithmetic refined a "
            "quantity that cannot change the CNS verdict once the table's own admissible arm is "
            "read. That is ninety-five reports of work on a non-binding quantity, and report "
            "180 named the cause -- a CNS sweep deciding a route that binds elsewhere -- "
            "without it being fixed."
        ),
    }


def l6_mechanism_is_disjoint_from_l4_admissible_set() -> dict[str, object]:
    """Finding 4: L6's two named arms are exactly the kind L4's closure excludes."""
    table = cns_compartment_kill_table()
    mechanism = tuple(a for a in table if a.name in ("nitrosourea", "prednisolone"))
    admissible = tuple(a.name for a in table if a.admissible_where_apoptosis_resistance_is_live)
    overlap = tuple(sorted({a.name for a in mechanism} & set(admissible)))
    return {
        "l6_named_mechanism": tuple(a.name for a in mechanism),
        "both_momp_dependent": all(a.momp_dependent for a in mechanism),
        "both_defeated_by_chemo_resistance": all(
            a.defeated_by_chemo_resistance for a in mechanism
        ),
        "arms_admissible_where_apoptosis_resistance_is_live": admissible,
        "overlap": overlap,
        "the_intersection_is_empty": overlap == (),
        "why_that_forbids_the_obvious_move": (
            "summing the nitrosourea and the glucocorticoid would clear the guarded bar in the "
            "CNS compartment, but both arms share two failure modes the program tracks. L4 is "
            "priced only on MOMP-independent arms because apoptosis resistance is live in the "
            "same universe. Closing L6 on MOMP-dependent arms would make L6's closure rest on "
            "an assumption L4's closure refuses, and the two could not hold in the same animal."
        ),
        "this_is_a_cross_route_conjunction_constraint": True,
        "and_it_explains_report_203": (
            "report 203 went looking for a MOMP-independent cellular effector rather than more "
            "chemotherapy for exactly this reason, without stating the constraint in this form."
        ),
    }


def the_binding_stratum_is_not_the_one_decided() -> dict[str, object]:
    """The ceiling on all of the above: the CNS is not L6's binding sub-compartment."""
    return {
        "what_the_deciding_sweep_prices": "the CNS compartment",
        "where_reports_120_126_133_180_put_the_binding_sub_compartment": "peripheral nerve",
        "report_120s_rule": (
            "the least accessible sub-population sets the requirement; egress can only lower it"
        ),
        "cns_access_is_not_endoneurial_reach": (
            "an arm's unit CNS access says nothing about its reach into the endoneurium. Report "
            "203 had to price endoneurial reach separately and left the reach fraction unowned."
        ),
        "so_this_module_relocates_the_openness_rather_than_discharging_it": True,
        "l6_remains": "PARTIAL",
        "report_180s_finding_is_still_unfixed": True,
        "what_would_actually_move_the_route": (
            "an owned endoneurial reach fraction for a MOMP-independent cellular effector, which "
            "report 203 priced at 1.33% daily to 17.60% fortnightly and could not assign."
        ),
    }


# --------------------------------------------------------------------------------------
# The sweep
# --------------------------------------------------------------------------------------


def _phi_closes_with_the_tandem_arm_admitted(phi: float) -> bool:
    best = max(
        (a.compartment_kill_per_day for a in _arms_that_clear_and_are_admissible()), default=0.0
    )
    return phi * _nitrosourea_kill_per_day() + best >= guarded_bar_per_day()


def sweep_phi_with_the_tandem_arm_admitted(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """The same sweep report 202 made PARAMETER_SENSITIVE, with the admissible arm admitted.

    ROBUSTLY_CLOSED, and trivially so: the admissible arm alone clears the guarded bar, so the
    swept quantity contributes nothing to the verdict. The point of running it is to demonstrate
    the non-bindingness rather than assert it -- a unanimous result here is evidence that the
    sweep measures the wrong thing, NOT evidence that the route closes.
    """
    phi_lo, phi_hi = corrected_phi_bracket()
    return sweep(
        "the nitrosourea's CNS penetration fraction, with the admissible arm admitted",
        phi_lo,
        phi_hi,
        _phi_closes_with_the_tandem_arm_admitted,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the tandem effector's unit CNS access, a modelled transfer (report 041) and not "
                "a canine measurement"
            ),
            (
                "report 203's exemption of a circulating cellular effector from report 126's "
                "delivery-arm corollary"
            ),
            (
                "the CNS compartment, which reports 120, 126, 133 and 180 say is NOT L6's "
                "binding sub-compartment -- so a unanimous verdict here closes nothing"
            ),
        ),
    )


# --------------------------------------------------------------------------------------
# Decision, limits, claim
# --------------------------------------------------------------------------------------


def decide_non_binding_sweep() -> dict[str, object]:
    """What report 205 settles. L6 stays PARTIAL; its openness is relocated, not discharged."""
    anchor = the_magnitude_anchor_is_a_regimen_class_transfer()
    estimators = the_two_estimators_disagree()
    nonbinding = the_deciding_sweep_is_non_binding()
    disjoint = l6_mechanism_is_disjoint_from_l4_admissible_set()
    stratum = the_binding_stratum_is_not_the_one_decided()
    result = sweep_phi_with_the_tandem_arm_admitted()
    return {
        "finding_1_regimen_class_transfer": anchor["the_cohort_is_not_on_the_modelled_regimen"],
        "finding_2_relative_disagreement": estimators["relative_disagreement"],
        "finding_3_the_sweep_is_non_binding": nonbinding["so_the_sweep_is_non_binding"],
        "finding_3_best_admissible_arm": nonbinding["arms_clearing_the_bar_and_admissible"],
        "finding_3_multiple_of_the_bar": nonbinding["best_as_a_multiple_of_the_bar"],
        "finding_4_intersection_is_empty": disjoint["the_intersection_is_empty"],
        "sweep_verdict": result.verdict.name,
        "closed_fraction": result.closed_fraction,
        "a_unanimous_sweep_here_is_not_a_closure": True,
        "route_status": stratum["l6_remains"],
        "status": (
            f"L6's deciding sweep varies the nitrosourea's CNS penetration over "
            f"{tuple(round(v, 6) for v in nonbinding['swept_over'])}. Of the "
            f"{nonbinding['n_arms_in_the_table']} arms in the program's table, "
            f"{len(nonbinding['arms_clearing_the_bar_and_admissible'])} clears the margin-guarded "
            f"bar of {nonbinding['guarded_bar_per_day']:.4f}/day in that compartment AND is "
            f"admissible where apoptosis resistance is live: "
            f"{', '.join(nonbinding['arms_clearing_the_bar_and_admissible'])}, at "
            f"{nonbinding['best_admissible_compartment_kill_per_day']:.4f}/day, "
            f"{nonbinding['best_as_a_multiple_of_the_bar']:.4f}x the bar, from a figure the arm "
            f"table already records as a pessimistic floor. With it admitted the swept quantity "
            f"can be set to zero and the compartment still clears, so the sweep is NON-BINDING. "
            f"Separately, the magnitude conjunct's anchor inverts a cohort in which two of "
            f"eighteen dogs received no treatment, which is a regimen-class transfer, and the "
            f"two conjuncts are two estimators of one quantity disagreeing by "
            f"{float(estimators['relative_disagreement']) * 100.0:.1f}%. None of this closes the "
            f"route: reports 120, 126, 133 and 180 put L6's binding sub-compartment in "
            f"peripheral nerve, where no arm's reach is owned. The openness is relocated, not "
            f"discharged. L6 stays PARTIAL."
        ),
    }


def what_the_non_binding_finding_does_not_establish() -> tuple[str, ...]:
    """The limits, stated before anything is claimed."""
    return (
        (
            "It does not close L6. The CNS compartment is not the route's binding "
            "sub-compartment, so clearing its arithmetic relocates the requirement rather than "
            "discharging it."
        ),
        (
            "A unanimous verdict from this module's sweep is evidence that the sweep measures "
            "the wrong quantity, NOT evidence that the route closes. It must never be read as a "
            "ROBUSTLY_CLOSED route."
        ),
        (
            "The tandem effector's unit CNS access is a modelled transfer (report 041), not a "
            "canine measurement. This module does not improve it; it shows the swept quantity is "
            "dominated by it."
        ),
        (
            "It does not own an endoneurial reach fraction, which is the quantity that would "
            "actually move the route and which report 203 could not assign."
        ),
        (
            "Showing the magnitude anchor is a regimen-class transfer does not supply a "
            "correctly-scoped anchor. No canine cohort on the modelled regimen exists, so "
            "removing this one would leave the route with no canine tether at all."
        ),
        (
            "The cross-route constraint of finding 4 is an argument against summing L6's two "
            "named arms. It is not an argument that any particular other arm closes the route."
        ),
        (
            "The two estimators' disagreement is computed at the pessimistic end of the "
            "penetration bracket against the cohort median. Other pairings of their ends give "
            "other figures, and the module reports the ends rather than only the comparison."
        ),
        (
            "Report 180's finding is restated and quantified here, not fixed. ``_decide_l6`` "
            "still decides on a CNS sweep."
        ),
    )


def non_binding_sweep_claim() -> Claim:
    """The claim, graded at what the enumeration supports and no higher."""
    decided = decide_non_binding_sweep()
    return Claim(
        name="l6_non_binding_sweep",
        statement=str(decided["status"]),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "Derived in report 205 by enumerating program_simulation.ARM_TABLE against the "
                "margin-guarded bar and l4_conjunction_pricing's admissibility predicate, with "
                "the corrected penetration bracket from l6_measured_population (report 200), the "
                "cohort inversion and its anchor from cns_kinetics (PMID 30022475), the arm "
                "figures' own provenance (reports 037, 041, 042) and report 203's delivery-arm "
                "exemption for a circulating cellular effector."
            ),
            note=(
                "Shows the quantity L6's deciding sweep varies cannot change the CNS verdict, "
                "and that the magnitude conjunct's anchor is a regimen-class transfer. It "
                "relocates the route's openness to the peripheral-nerve stratum; it does not "
                "close the route, and its own sweep's unanimity must not be read as a closure."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "the tandem effector's unit CNS access, a modelled transfer and not a "
                    "canine measurement"
                ),
                (
                    "report 203's exemption of a circulating cellular effector from report 126's "
                    "delivery-arm corollary"
                ),
                "the arm table's MOMP-dependence and chemotherapy-resistance flags as recorded",
                (
                    "report 200's corrected penetration bracket, read at both ends rather than "
                    "one"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "L4", "sanctuary", "report_205", "negative_result"),
    )


__all__ = [
    "COHORT_COMPOSITION_30022475",
    "REGIMEN_CLASS_TRANSFER",
    "ArmCompartmentKill",
    "cns_compartment_kill_table",
    "decide_non_binding_sweep",
    "guarded_bar_per_day",
    "l6_mechanism_is_disjoint_from_l4_admissible_set",
    "non_binding_sweep_claim",
    "sweep_phi_with_the_tandem_arm_admitted",
    "the_binding_stratum_is_not_the_one_decided",
    "the_deciding_sweep_is_non_binding",
    "the_magnitude_anchor_is_a_regimen_class_transfer",
    "the_two_estimators_disagree",
    "what_the_non_binding_finding_does_not_establish",
]
