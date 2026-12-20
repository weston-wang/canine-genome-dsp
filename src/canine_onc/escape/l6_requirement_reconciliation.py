"""The two requirement figures `binding_stratum_served` carries are one formula at two
compositions, and under a disjunction the MINIMUM governs -- which report 203's own bracket
already puts entirely below report 210's figure.

Report 216 recorded as its limit 9 that this conjunct carries two requirement figures in different
units. Report 217 made the consequence executable: the same sweep is ROBUSTLY_OPEN against report
210's figure and PARAMETER_SENSITIVE against report 203's, so *the conjunct's robustness depends on
which of its own figures is used*. Neither report chose between them, and both said the
reconciliation was owed. This module pays it.

The two figures, from their own owners
---------------------------------------
**Report 210.** ``l6_arm_access_resolution.REQUIRED_NERVE_ENGAGEMENT`` is documented in its own
comment as "endoneurial engagement the trafficking arm needs to clear the guarded bar **on its
own**, ``guarded_bar / kill_per_day``". It is the margin-guarded bar divided by the tandem
CD19/CD20 effector's gross rate: a continuous rate-scaling fraction, with no cycle conversion and
no cytotoxicity divisor.

**Report 203.** ``l6_second_effector_composition.reach_required`` is the per-cycle fraction of the
endoneurial target population a **second** effector must engage so that, *composed with* report
197's recruitment-competent phagocytic arm, the residual deficit is covered. It converts a residual
rate ``q`` into a per-cycle kill fraction by ``1 - exp(-q*dt)`` and then divides by the measured in
vitro cytotoxicity.

They are the same question -- what fraction of this stratum must an arm engage -- asked at two
different compositions, in two different currencies, of two different arms. **They are not
competing estimates of one quantity, and nothing in the package said so.**

The three differences, named and sized
---------------------------------------
1. **Composition.** Report 210's arm must cover the whole guarded bar. Report 203's must cover only
   the residual left by report 197's arm. ``composition_ratio()`` is that ratio of rates, computed
   from both owners.
2. **Currency.** A per-day rate scaled by an engagement fraction, against a per-cycle population
   fraction obtained through ``1 - exp(-q*dt)`` and divided by an in vitro cytotoxicity. These are
   different kinds of number and no single conversion exists without stating the interval and the
   cytotoxicity. ``alone_requirement_on_the_composed_basis()`` states both and converts.
3. **Arm.** A tandem CD19/CD20 effector parameterised by a per-day rate, against NK and CIK cells
   parameterised by in vitro kill fractions.

The result that settles it
---------------------------
Report 203's thirty-six composition corners give required reaches from
``composed_requirement_bracket()``'s low end to its high end. **The whole bracket lies below report
210's figure** -- the maximum composed requirement, at the Ccr2-null arm with the lowest
cytotoxicity on a fortnightly interval, is still smaller than the alone requirement. The two
figures do not overlap and they are not in tension: they are **ordered**, and the ordering is
exactly what composition predicts.

So the reconciliation is not a choice between estimates. It is a statement about which question the
conjunct asks.

And the conjunct asks the disjunctive question
-----------------------------------------------
``binding_stratum_served``'s own statement says the stratum "must be served by SOME arm. This
conjunct is arm-agnostic: it is a requirement on whichever arm closes L6, not on a particular one,
which is why it is a conjunct while the chemotherapeutic and cellular-effector requirements are two
arms of a **DISJUNCTION** that ClosureConjunct cannot express."

A disjunction is satisfied by its easiest disjunct. **So the governing requirement is the MINIMUM
over arms and compositions, not the maximum**, and deciding this conjunct against report 210's
figure prices the hardest available arm acting alone when an easier composed one is on the table.

**Report 120's rule does not say otherwise, and conflating the two is its own defect.** Report 120
established that eradication is a conjunction over *sub-populations*, so the least accessible
sub-population sets the requirement. That is a rule about the TARGET. Applying it across *arms*
would make every route's requirement the worst arm's, which is the opposite of what a therapeutic
disjunction means. See ``report_120s_rule_is_about_the_target_not_the_arm``.

What this does and does not do
-------------------------------
It replaces "two figures, no basis for choosing" with one governing requirement and a stated reason.
It raises the deciding sweep's closed fraction accordingly.

**It does not meet the conjunct.** ``binding_stratum_served.met`` is computed from
``l6_site_resolution``'s structured booleans -- ``reached_intraventricularly or
reached_systemically`` -- and not from any rate comparison. Reconciling the requirement changes
*what would meet it*, never *whether it is met*. See
``reconciling_the_requirement_does_not_meet_it``.

And the smallest requirement rests on an arm that fails the guard
------------------------------------------------------------------
The composed bracket's low end exists only because report 197's recruitment-competent phagocytic
arm is supplying most of the rate -- and report 202 recorded that this arm stands at 0.9002x of the
guarded requirement at its worst measured E:T. **The composition that gives the smallest requirement
rests on an arm that does not clear on its own.** That is declared here rather than discovered
later; see ``the_minimum_rests_on_an_arm_that_fails_the_guard``.

A fourth finding, and it is the largest contradiction in the route
-------------------------------------------------------------------
``program_simulation.ARM_TABLE`` gives the tandem CD19/CD20 effector a ``cns_access`` of **1.0**,
while ``l6_site_resolution.binding_subcompartment()`` records the binding stratum as
``reached_systemically=False``. The simulator credits the arm with *complete* access to a
compartment whose governing stratum the site record says it does not reach at all. Report 208 found
the predicate-versus-field contradiction in general; this is its maximum instance, for the exact arm
whose reach report 210 called inexpressible. See ``the_cns_access_contradiction``.

**Nothing in the ledger moves.** ``binding_stratum_served`` stays UNMET, L6 stays PARTIAL, the
lymphoma programme stays NOT DURABLE. Read ``program_closure_summary()``; do not assert it.

Credit
-------
Both requirement figures are read from their owners -- ``l6_arm_access_resolution`` (report 210) and
``l6_second_effector_composition`` (report 203). The guarded bar comes from
``lymphoma_closure_program``; the arm rate and access number from ``program_simulation``. No figure
is redeclared. Limitations in :func:`what_the_requirement_reconciliation_does_not_establish` (eleven).
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_arm_access_resolution import (
    NERVE_ENGAGEMENT_SWEEP,
    REQUIRED_NERVE_ENGAGEMENT,
)
from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY, MARGIN_GUARD
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "RECONCILING_THE_REQUIREMENT_DOES_NOT_MEET_IT",
    "THE_CONJUNCT_IS_A_DISJUNCTION_SO_THE_MINIMUM_GOVERNS",
    "THE_SIMULATOR_AND_THE_STRATUM_RECORD_CONTRADICT_BY_THE_MAXIMUM",
    "THE_TWO_FIGURES_ARE_ONE_FORMULA_AT_TWO_COMPOSITIONS",
    "RequirementBasis",
    "alone_requirement",
    "alone_requirement_on_the_composed_basis",
    "composed_requirement_bracket",
    "composition_ratio",
    "decide_requirement_reconciliation",
    "reconciling_the_requirement_does_not_meet_it",
    "report_120s_rule_is_about_the_target_not_the_arm",
    "requirement_bases",
    "requirement_reconciliation_claim",
    "sweep_engagement_against_report_210",
    "sweep_engagement_against_the_governing_requirement",
    "the_bridge_between_the_two_figures",
    "the_cns_access_contradiction",
    "the_governing_requirement",
    "the_minimum_rests_on_an_arm_that_fails_the_guard",
    "what_the_requirement_reconciliation_does_not_establish",
]


THE_TWO_FIGURES_ARE_ONE_FORMULA_AT_TWO_COMPOSITIONS: str = (
    "Report 210's figure is guarded_bar / kill_per_day for the tandem CD19/CD20 effector acting "
    "ALONE -- its own comment says so. Report 203's is the per-cycle fraction a SECOND effector "
    "must engage so that, composed with report 197's recruitment-competent phagocytic arm, the "
    "RESIDUAL is covered. Same question, two compositions, two currencies, two arms. They are not "
    "competing estimates of one quantity, and until this module nothing in the package said so."
)

THE_CONJUNCT_IS_A_DISJUNCTION_SO_THE_MINIMUM_GOVERNS: str = (
    "binding_stratum_served's own statement says the stratum 'must be served by SOME arm' and that "
    "the chemotherapeutic and cellular-effector requirements 'are two arms of a DISJUNCTION that "
    "ClosureConjunct cannot express'. A disjunction is satisfied by its easiest disjunct, so the "
    "governing requirement is the MINIMUM over arms and compositions. Deciding the conjunct against "
    "report 210's figure prices the hardest available arm acting alone while an easier composed one "
    "is on the table, and report 217 showed that choice flips the robustness verdict."
)

THE_SIMULATOR_AND_THE_STRATUM_RECORD_CONTRADICT_BY_THE_MAXIMUM: str = (
    "program_simulation.ARM_TABLE gives the tandem CD19/CD20 effector a cns_access of 1.0 -- "
    "COMPLETE access -- while l6_site_resolution.binding_subcompartment() records the binding "
    "stratum as reached_systemically=False. One says all of it, the other says none of it, about "
    "the same arm and the same compartment. Report 208 found the predicate-versus-field "
    "contradiction in general; this is its maximum instance, and it is for the exact arm whose "
    "reach into this stratum report 210 called inexpressible. Nothing here repairs it: the repair "
    "is report 210's named-not-built per-stratum cns_access, now also needing a direction "
    "(report 216) and a transport mode (report 217)."
)

RECONCILING_THE_REQUIREMENT_DOES_NOT_MEET_IT: str = (
    "binding_stratum_served.met is computed from l6_site_resolution's structured booleans -- "
    "reached_intraventricularly or reached_systemically -- and not from any comparison of an "
    "engagement fraction against a requirement. So reconciling the two requirement figures changes "
    "WHAT WOULD MEET the conjunct and never WHETHER IT IS MET. The conjunct stays UNMET on the same "
    "two booleans it was UNMET on before. Invariant 7: an open route is never promoted to closed."
)


def _guarded_bar() -> float:
    """The margin-guarded bar, from its owners. Not redeclared."""
    return LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)


def _tandem_arm():
    """The tandem CD19/CD20 effector row, read from ARM_TABLE."""
    from canine_onc.escape.program_simulation import ARM_TABLE

    return next(a for a in ARM_TABLE if "tandem" in a.name)


@dataclass(frozen=True, slots=True)
class RequirementBasis:
    """One requirement figure and the basis that produced it.

    ``currency`` is recorded because the two figures are in different ones and the package has
    compared them as though they were not. ``composition`` says what the arm must cover.
    """

    owner: str
    report: int
    figure: float
    currency: str
    composition: str
    arm: str

    def __post_init__(self) -> None:
        if not 0.0 < self.figure <= 1.0:
            raise ValueError(f"an engagement fraction must lie in (0, 1], got {self.figure}")
        if not self.currency or not self.composition:
            raise ValueError("a requirement figure without a currency and a composition is the defect")


def alone_requirement() -> float:
    """Report 210's figure, recomputed from its own inputs as a check on the stored constant."""
    return _guarded_bar() / _tandem_arm().kill_per_day


def composed_requirement_bracket() -> tuple[float, float]:
    """Report 203's required reach over its thirty-six composition corners.

    The low end is the smallest POSITIVE requirement; corners requiring nothing (the phagocytic arm
    closes the operator unaided) return 0.0 and are excluded, because a requirement of zero is not
    a requirement this conjunct can be decided against.
    """
    from canine_onc.escape.l6_second_effector_composition import composition_corner_table

    reaches = [c.required_reach for c in composition_corner_table() if c.required_reach > 0.0]
    return min(reaches), max(reaches)


def composition_ratio() -> float:
    """Guarded bar over the residual rate at the smallest positive composed requirement."""
    from canine_onc.escape.l6_second_effector_composition import composition_corner_table

    rows = [c for c in composition_corner_table() if c.required_reach > 0.0]
    smallest = min(rows, key=lambda c: c.required_reach)
    return _guarded_bar() / smallest.required_q_per_day


def alone_requirement_on_the_composed_basis(
    *, interval_days: float = 1.0, kill_fraction: float = 0.615
) -> float:
    """Report 210's requirement expressed in report 203's currency.

    Converting needs two things report 210's figure does not carry: a dosing interval and an in
    vitro cytotoxicity. Both are stated as arguments rather than assumed silently. The defaults are
    report 203's daily interval and its lowest canine cytotoxicity figure (CIK 10:1), which is the
    conservative end.
    """
    if interval_days <= 0.0:
        raise ValueError("interval_days must be positive")
    if not 0.0 < kill_fraction <= 1.0:
        raise ValueError("kill_fraction must lie in (0, 1]")
    per_cycle = 1.0 - math.exp(-_guarded_bar() * interval_days)
    return per_cycle / kill_fraction


def requirement_bases() -> tuple[RequirementBasis, ...]:
    """Both figures with their bases, so they can never again be compared bare."""
    lo, hi = composed_requirement_bracket()
    return (
        RequirementBasis(
            owner="l6_arm_access_resolution.REQUIRED_NERVE_ENGAGEMENT",
            report=210,
            figure=REQUIRED_NERVE_ENGAGEMENT,
            currency=(
                "a continuous rate-scaling fraction: the arm's per-day rate multiplied by the "
                "engagement fraction must clear the guarded bar. No cycle conversion, no "
                "cytotoxicity divisor"
            ),
            composition="ALONE -- the arm must cover the whole margin-guarded bar",
            arm="tandem CD19/CD20 effector, parameterised by a per-day rate",
        ),
        RequirementBasis(
            owner="l6_second_effector_composition.reach_required",
            report=203,
            figure=lo,
            currency=(
                "a per-cycle fraction of the endoneurial target population: the residual rate is "
                "converted by 1 - exp(-q*dt) and divided by the measured in vitro cytotoxicity"
            ),
            composition=(
                "COMPOSED -- the arm must cover only the residual left by report 197's "
                "recruitment-competent phagocytic arm"
            ),
            arm="NK or CIK cells, parameterised by an in vitro kill fraction",
        ),
        RequirementBasis(
            owner="l6_second_effector_composition.reach_required",
            report=203,
            figure=hi,
            currency="the same as the row above",
            composition=(
                "COMPOSED, at the joint pessimistic corner: the Ccr2-null arm, the lowest canine "
                "cytotoxicity, a fortnightly interval. This is the corner report 203's own "
                "deciding sweep uses, and it is right for report 203's question"
            ),
            arm="the same as the row above",
        ),
    )


def the_bridge_between_the_two_figures() -> dict:
    """Decompose the gap between the two figures into its three named parts."""
    alone = alone_requirement()
    lo, hi = composed_requirement_bracket()
    on_basis = alone_requirement_on_the_composed_basis()
    return {
        "alone_requirement": alone,
        "stored_constant": REQUIRED_NERVE_ENGAGEMENT,
        "recomputation_agrees": abs(alone - REQUIRED_NERVE_ENGAGEMENT) < 1e-6,
        "composed_requirement_low": lo,
        "composed_requirement_high": hi,
        "the_whole_composed_bracket_lies_below_the_alone_figure": hi < alone,
        "full_ratio_alone_over_composed_low": alone / lo,
        "composition_ratio_on_the_rate": composition_ratio(),
        "alone_requirement_on_the_composed_basis": on_basis,
        "residual_factor_after_the_currency_change": on_basis / lo,
        "what_the_decomposition_shows": (
            "the gap is not disagreement. It is the product of a composition factor -- whole bar "
            "against residual -- and a currency factor -- a per-day rate against a per-cycle "
            "fraction divided by an in vitro cytotoxicity. Neither factor is an error in either "
            "report, and each figure is correct for the question its own report asks"
        ),
        "why_the_decomposition_is_not_exact": (
            "the cycle conversion 1 - exp(-q*dt) is nonlinear, so the two factors do not multiply "
            "to the full ratio exactly. The residual is reported rather than absorbed"
        ),
    }


def report_120s_rule_is_about_the_target_not_the_arm() -> dict:
    """Guard against the misapplication this reconciliation could invite."""
    return {
        "report_120s_rule": (
            "eradication is a conjunction over SUB-POPULATIONS, so the least accessible "
            "sub-population sets the requirement. One sealed fraction restores the sealed "
            "requirement however well the rest is served"
        ),
        "what_it_is_about": "the TARGET -- which cells must be reached",
        "what_it_is_not_about": "the ARM -- which agent reaches them",
        "why_the_distinction_matters_here": (
            "applying report 120 across arms would make every route's requirement the worst arm's, "
            "which is the opposite of what a therapeutic disjunction means: you may choose your "
            "arm, you may not choose your tumour. The stratum rule and the arm rule point in "
            "opposite directions and both are correct in their own domain"
        ),
        "what_is_unchanged": (
            "report 120's rule still governs the choice of STRATUM. The sealed distal endoneurium "
            "still sets the requirement and the CSF-facing proximal root is still not credited -- "
            "that is report 216's finding and this module does not touch it"
        ),
    }


def the_minimum_rests_on_an_arm_that_fails_the_guard() -> dict:
    """The declared cost of taking the minimum."""
    lo, _hi = composed_requirement_bracket()
    return {
        "the_governing_figure": lo,
        "what_it_rests_on": (
            "report 197's recruitment-competent phagocytic arm supplying most of the rate, so that "
            "only a residual is left for the trafficking effector to cover"
        ),
        "the_arm_does_not_clear_alone": (
            "report 202 recorded that arm at 0.9002x of the guarded requirement at its worst "
            "measured E:T, and 1.0110x unguarded. So the composition that gives the smallest "
            "requirement rests on an arm that fails the margin guard on its own"
        ),
        "why_that_is_not_circular": (
            "the composition does not use the phagocytic arm to meet its own requirement. It uses "
            "it to lower the residual, and the second effector covers what is left. A composition "
            "of two sub-bar arms can clear a bar; that is what composition is for"
        ),
        "why_it_is_declared_anyway": (
            "because the smallest requirement in the package is contingent on an arm the package "
            "itself refuses at its worst corner, and a reader taking 0.83% as the requirement "
            "without that contingency would be reading a number out of its basis -- which is the "
            "defect class this whole sequence of reports is about"
        ),
    }


def the_cns_access_contradiction() -> dict:
    """ARM_TABLE says 1.0, the site record says False, about the same arm and compartment."""
    from canine_onc.escape.l6_site_resolution import binding_subcompartment

    arm = _tandem_arm()
    stratum = binding_subcompartment()
    return {
        "arm": arm.name,
        "arm_table_cns_access": arm.cns_access,
        "binding_stratum": stratum.name,
        "reached_systemically": stratum.reached_systemically,
        "reached_intraventricularly": stratum.reached_intraventricularly,
        "the_contradiction": THE_SIMULATOR_AND_THE_STRATUM_RECORD_CONTRADICT_BY_THE_MAXIMUM,
        "it_is_the_maximum_possible": arm.cns_access == 1.0 and not stratum.reached_systemically,
        "which_one_is_load_bearing": (
            "the site record. binding_stratum_served's met is computed from it, and the simulator's "
            "cns_access feeds state_kill_per_day, which no route decision reads for this conjunct. "
            "So the contradiction does not currently change a verdict -- it means the two halves of "
            "the package disagree about the same fact and only one of them is consulted"
        ),
        "not_repaired_here": (
            "repairing it is report 210's named-not-built per-stratum cns_access, which report 216 "
            "showed needs a direction and report 217 showed needs a transport mode. Setting the "
            "access number by hand in either direction would be inventing the quantity this whole "
            "sequence refuses to invent"
        ),
    }


def the_governing_requirement() -> dict:
    """The reconciled requirement for an arm-agnostic, disjunctive conjunct."""
    lo, hi = composed_requirement_bracket()
    return {
        "governing_figure": lo,
        "basis": (
            "the minimum over report 203's thirty-six composition corners, because "
            "binding_stratum_served is arm-agnostic and its own statement names the arms as a "
            "DISJUNCTION. A disjunction is satisfied by its easiest disjunct"
        ),
        "the_alone_figure_is_not_withdrawn": (
            "report 210's figure remains correct for report 210's question -- what a trafficking "
            "arm needs to clear the guarded bar unaided -- and remains the right number to quote "
            "for a single-arm programme. It is not the governing figure for a disjunctive conjunct"
        ),
        "report_203s_pessimistic_corner_is_not_withdrawn_either": (
            f"its deciding sweep uses the joint pessimistic corner at {hi:.6f}, which is right for "
            f"report 203's question -- does THIS composition close. Three figures, three questions, "
            f"no contradiction once the questions are separated"
        ),
        "the_contingency": the_minimum_rests_on_an_arm_that_fails_the_guard(),
        "and_it_does_not_meet_the_conjunct": RECONCILING_THE_REQUIREMENT_DOES_NOT_MEET_IT,
    }


def sweep_engagement_against_the_governing_requirement() -> RobustnessResult:
    """Sweep the endoneurial engagement fraction against the reconciled governing requirement."""
    needed, _hi = composed_requirement_bracket()
    lo, hi = NERVE_ENGAGEMENT_SWEEP
    return sweep(
        "endoneurial engagement fraction, against the reconciled governing requirement",
        lo,
        hi,
        lambda engagement: engagement >= needed,
        contingent_on=(
            (
                "that the conjunct is disjunctive over arms, which its own statement says and this "
                "module argues from that statement rather than asserting"
            ),
            (
                "that report 197's recruitment-competent phagocytic arm is supplying the rest of "
                "the rate. It stands at 0.9002x of the guarded requirement at its worst measured "
                "E:T, so the smallest requirement in the package rests on an arm the package "
                "refuses at that corner"
            ),
            (
                "that the engagement fraction itself exists as a measurable quantity for some arm. "
                "It is unmeasured in every species -- reports 203, 207, 210, 215, 216 and 217 all "
                "left it unowned, and so does this one"
            ),
        ),
    )


def sweep_engagement_against_report_210() -> RobustnessResult:
    """The same sweep against report 210's alone-requirement, kept for comparison.

    This is not the governing figure. It is here so the difference the reconciliation makes is
    executable rather than editorial, in the same spirit as report 217's pair.
    """
    lo, hi = NERVE_ENGAGEMENT_SWEEP
    return sweep(
        "endoneurial engagement fraction, against report 210's alone-requirement",
        lo,
        hi,
        lambda engagement: engagement >= REQUIRED_NERVE_ENGAGEMENT,
        contingent_on=(
            (
                "that a single trafficking arm must clear the whole guarded bar unaided, which is "
                "report 210's question and not the conjunct's"
            ),
        ),
    )


def reconciling_the_requirement_does_not_meet_it() -> dict:
    """State plainly what the reconciliation cannot do."""
    from canine_onc.escape.l6_site_resolution import binding_subcompartment

    stratum = binding_subcompartment()
    return {
        "the_conjuncts_met_is_computed_from": (
            "l6_site_resolution's structured booleans: reached_intraventricularly or "
            "reached_systemically"
        ),
        "reached_intraventricularly": stratum.reached_intraventricularly,
        "reached_systemically": stratum.reached_systemically,
        "so_the_conjunct_is": "UNMET, on the same two booleans as before",
        "what_the_reconciliation_changes": "what would meet the conjunct, not whether it is met",
        "what_would_now_meet_it": (
            "an arm with a demonstrated engagement of the sealed distal endoneurium at or above "
            "the governing figure, plus report 207's 3 to 109 days of sustained expansion. The "
            "figure is smaller than the package has been quoting, and it is still unowned"
        ),
        "invariant_7": (
            "an open route is never promoted to closed, and a requirement that becomes smaller is "
            "not a requirement that is met"
        ),
    }


def decide_requirement_reconciliation() -> dict:
    """The whole reconciliation, assembled. Reports status; asserts no closure."""
    bridge = the_bridge_between_the_two_figures()
    governing = the_governing_requirement()
    r_gov = sweep_engagement_against_the_governing_requirement()
    r210 = sweep_engagement_against_report_210()
    return {
        "bases": tuple(
            {"owner": b.owner, "report": b.report, "figure": b.figure, "composition": b.composition}
            for b in requirement_bases()
        ),
        "the_two_figures_are_one_formula_at_two_compositions": (
            THE_TWO_FIGURES_ARE_ONE_FORMULA_AT_TWO_COMPOSITIONS
        ),
        "bridge": bridge,
        "the_conjunct_is_a_disjunction_so_the_minimum_governs": (
            THE_CONJUNCT_IS_A_DISJUNCTION_SO_THE_MINIMUM_GOVERNS
        ),
        "report_120s_rule": report_120s_rule_is_about_the_target_not_the_arm(),
        "governing_requirement": governing,
        "cns_access_contradiction": the_cns_access_contradiction(),
        "sweep_against_the_governing_requirement": r_gov.verdict.name,
        "sweep_against_the_governing_requirement_closed_fraction": r_gov.closed_fraction,
        "sweep_against_report_210": r210.verdict.name,
        "sweep_against_report_210_closed_fraction": r210.closed_fraction,
        "what_the_reconciliation_buys": (
            f"the deciding sweep's closed fraction rises from "
            f"{r210.closed_fraction:.6f} to {r_gov.closed_fraction:.6f} -- and both are still "
            f"PARAMETER_SENSITIVE on a quantity nobody has measured"
        ),
        "conjunct": {
            "conjunct": "binding_stratum_served",
            "status": "UNMET",
            "route_status": "PARTIAL",
            "programme_verdict": "NOT DURABLE",
            "why_the_reconciliation_does_not_move_it": (
                RECONCILING_THE_REQUIREMENT_DOES_NOT_MEET_IT
            ),
        },
        "read_the_program_summary_do_not_assert_it": (
            "program_closure_summary() remains the only statement of the verdict. L6 is PARTIAL "
            "and the lymphoma programme is NOT DURABLE."
        ),
    }


def requirement_reconciliation_claim() -> Claim:
    """The gradeable claim: a derivation about the package's own figures, not about biology."""
    bridge = the_bridge_between_the_two_figures()
    governing = the_governing_requirement()
    return Claim(
        name="l6-requirement-reconciliation",
        statement=(
            f"binding_stratum_served's two requirement figures are one formula at two "
            f"compositions, in two currencies, for two arms. Report 210's "
            f"{REQUIRED_NERVE_ENGAGEMENT:.6f} is the engagement a trafficking arm needs to clear "
            f"the guarded bar ALONE; report 203's composed bracket runs from "
            f"{bridge['composed_requirement_low']:.6f} to "
            f"{bridge['composed_requirement_high']:.6f} and lies ENTIRELY BELOW it. The conjunct "
            f"is arm-agnostic and its own statement names the arms as a disjunction, so the "
            f"governing requirement is the minimum, "
            f"{governing['governing_figure']:.6f} -- which rests on report 197's arm, itself at "
            f"0.9002x of the guarded requirement at its worst E:T. The conjunct stays UNMET, "
            f"because its met is computed from structured booleans and not from this comparison."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_arm_access_resolution.REQUIRED_NERVE_ENGAGEMENT (report 210); "
                "l6_second_effector_composition.composition_corner_table (report 203); "
                "lymphoma_closure_program.LYMPHOMA_BAR_PER_DAY and MARGIN_GUARD; "
                "program_simulation.ARM_TABLE; report 197 l6_effector_rate_factorisation; "
                "report 202 l6_margin_guard_application; report 120's sub-population rule"
            ),
            note=(
                "A derivation over the package's own figures. It introduces no measurement and no "
                "transfer: every input is read from its owner and the only new content is the "
                "basis each figure carries and the ordering that follows. It changes what would "
                "meet the conjunct and not whether it is met. Invariant 7: no open route is "
                "promoted here."
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the sealed distal endoneurium, which under report 120's rule sets the "
                "requirement. Report 120's rule is about the target and not the arm, and this "
                "module argues the arm side from the conjunct's own disjunction language"
            ),
            stipulated_inputs=(
                "that binding_stratum_served is disjunctive over arms, as its own statement says",
                (
                    "that a composition resting on an arm which fails the margin guard at its "
                    "worst E:T may still supply the governing requirement"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "binding_stratum_served", "reconciliation", "report-218"),
    )


def what_the_requirement_reconciliation_does_not_establish() -> tuple[str, ...]:
    """Eleven limits."""
    return (
        (
            "THAT THE CONJUNCT MOVES. binding_stratum_served stays UNMET, L6 stays PARTIAL, the "
            "programme stays NOT DURABLE. Its met is computed from l6_site_resolution's structured "
            "booleans, not from any requirement comparison, so a smaller requirement changes what "
            "would meet it and nothing else."
        ),
        (
            "AN ENGAGEMENT FRACTION. The governing figure is what an arm would have to deliver. No "
            "arm has a measured endoneurial engagement in any species -- reports 203, 207, 210, "
            "215, 216 and 217 each left it unowned and so does this one."
        ),
        (
            "THAT REPORT 210'S FIGURE WAS WRONG. It is correct for its own question -- what a "
            "trafficking arm needs to clear the guarded bar unaided -- and remains the right "
            "number for a single-arm programme. What was wrong was comparing it with report 203's "
            "as though they estimated one quantity."
        ),
        (
            "THAT REPORT 203'S PESSIMISTIC CORNER WAS WRONG EITHER. Its deciding sweep uses the "
            "joint pessimistic corner, which is right for the question 'does THIS composition "
            "close'. Three figures, three questions."
        ),
        (
            "THAT THE SMALLEST REQUIREMENT IS FREE OF CONTINGENCY. It rests on report 197's "
            "recruitment-competent phagocytic arm, which report 202 recorded at 0.9002x of the "
            "guarded requirement at its worst measured E:T. A composition of two sub-bar arms can "
            "clear a bar, and the contingency is still declared."
        ),
        (
            "THAT THE DECOMPOSITION IS EXACT. The cycle conversion is nonlinear, so the "
            "composition factor and the currency factor do not multiply to the full ratio. The "
            "residual is reported rather than absorbed."
        ),
        (
            "A SINGLE CURRENCY FOR THE CONJUNCT. Converting report 210's figure to report 203's "
            "basis requires a dosing interval and an in vitro cytotoxicity that report 210's "
            "figure does not carry. Both are passed as arguments here; neither is intrinsic to the "
            "conjunct, which still has no native unit."
        ),
        (
            "A REPAIR OF THE cns_access CONTRADICTION. ARM_TABLE says 1.0 for the tandem effector "
            "and the site record says reached_systemically=False, which is the maximum possible "
            "disagreement about one arm and one compartment. Repairing it is report 210's "
            "named-not-built per-stratum cns_access, now also needing a direction (report 216) and "
            "a transport mode (report 217). Setting the number by hand would invent the quantity."
        ),
        (
            "THAT REPORT 120'S RULE IS WEAKENED. It still governs the choice of stratum: the "
            "sealed distal endoneurium sets the requirement and the CSF-facing proximal root is "
            "not credited. What is refused is applying a TARGET-side rule to the ARM side."
        ),
        (
            "ANY CHANGE TO ClosureConjunct. The disjunction still cannot be expressed in the "
            "structure, which is why this reconciliation lives in a module and not in the "
            "conjunct. An arm field on ClosureConjunct remains named and not built."
        ),
        (
            "A BIOLOGICAL RESULT OF ANY KIND. Every input is read from an owner inside this "
            "package. The claim is graded DERIVED for that reason, and a reader looking for new "
            "evidence about canine nerve should read reports 215 to 217 instead."
        ),
    )
