"""L6, binding stratum: access is robustly sufficient, and that is the problem.

Report 230. Follows reports 226-229.

This report set out to CLOSE ``binding_stratum_served`` by simulation, over the quantities
report 229 found unowned, rather than reporting them unowned. It did not close it. What it
found instead inverts the route's explanation, which is worth more than the attempt was.

**Method, and why it is not a Hill model.** The package's own ``ARM_TABLE`` prices every
arm by class allocation, by a measured depletion rate, or by a bracketed transfer. Not one
of the seven is derived from an IC50 through a pharmacodynamic model, and
``l10_cb839_canine_potency.an_ic50_is_not_a_flux_suppression_fraction`` records the refusal
in terms that apply here: reading a potency as a rate is "a units error dressed as
evidence". A Hill-derived rate would not be commensurable with the 0.099/day bar, which is
itself a measured depletion rate. So no exposure-response model is fitted here.

What is used instead is a **parameter-free inequality**. For any exposure-response that is
monotone non-decreasing in concentration -- which every pharmacodynamic model in use
satisfies, Hill included, at any cooperativity and any EC50 -- a compartment whose unbound
target-site concentration is at or above the reference compartment's delivers at or above
the reference rate:

    phi_nerve >= 1  =>  k_nerve >= k_systemic,  with no fitted parameter.

That removes all three quantities report 229 found unowned -- the canine lymphoma taxane
potency, the lymphoma-cell partition ratio, and the canine free fraction -- from the
argument. None of them is needed to sign the inequality. Only ``phi_nerve >= 1`` is.

**The sweep.** ``phi_nerve`` is the composite of two measured steps (report 229): 4.4 at the
blood-nerve barrier times the intracellular partition. The intracellular factor is the one
report 229 showed is owned for nerve parenchymal cells and not for lymphoma cells. So it is
swept, over the full span of cross-cell-type partition values the source itself measures,
0.41 to 11.0. The package's own ``sweep`` returns **ROBUSTLY_CLOSED, closed_fraction 1.0**:
``phi_nerve >= 1`` everywhere in that span. The breakeven is a partition factor of
1/4.4 = 0.2273, which lies **1.8-fold below the lowest value the source measured for any
drug in any tissue**. Access to the binding stratum is not marginal; it is robust.

**Which inverts the route's explanation.** The sanctuary reading of this stratum requires
that the arm does not get there. It gets there, with a surplus, robustly. So the reason the
compartment was not cleared in the one dog given a regimen that looked adequate (PMID
24419974) is more likely pharmacodynamic or niche-mediated -- L5 or L8 -- than geometric.
Report 228 left the stratum's character UNDETERMINED between a sanctuary, an inadequate
regimen, and an L5/L8 route in a particular anatomy. **This report does not resolve that
three-way, but it moves weight off the first branch and onto the other two**, on an
owned quantity rather than on an absence.

That is not a closure, and relocating the stratum would not be one either. L5 and L8 are
closed WITH SCOPE, and whether either scope reaches the endoneurium is report 229's open
roadmap item. Moving an unresolved stratum into a route whose closure may not cover it
relocates an open problem rather than closing one.

**Why none of this moves the conjunct, by design.** ``binding_stratum_served`` reads
``SubCompartment.is_served``, which is the CLEARANCE booleans (CORRECTED AT REPORT 243: it now
reads ``is_served_under_the_bar``, those same booleans conjoined with a typed grade each; the
reading below is unaffected, since the gate still reads clearance). Report 225 rewired it there
deliberately, having verified that correcting a single DELIVERY boolean would flip the
conjunct to met, L6 to CLOSED and the programme to DURABLE -- "a correction of fact would
have manufactured a durability verdict, which invariant 7 forbids". Everything this report
establishes is about delivery and exposure. The conjunct is wired so that exactly this
class of finding cannot move it, and that wiring is correct: access being sufficient is not
evidence the compartment was cleared. Report 228 showed the clearance boolean rests on a
real negative outcome and stays False.

So the architecture refused this report's attempt, for a reason installed four reports
earlier, and the refusal is recorded rather than worked around.

**One owned identity falls out, and one inconsistency with it.** ``required_penetration`` at
the backbone sweep's FLOOR is exactly 1.0, because the floor and the unguarded bar are the
same number: a sanctuary must be perfectly permeable merely to meet the UNGUARDED bar there.
Against the GUARDED bar the figure is 1.1, so no penetration whatever suffices. That gap is
itself a finding: ``required_penetration`` defaults to ``cns_kinetics._BAR`` = 0.090/day
while ``guard_consistency_audit`` lists L6 among the routes applying the 10% guard, so two
helpers price this route against different thresholds and nothing compares them. Both
figures are reported here rather than one being silently preferred. Over the backbone sweep
(0.090-0.270/day) the nerve compartment clears
the guarded bar on **90.16%** of samples -- PARAMETER_SENSITIVE -- and the 9.84% where it
fails is exactly where the systemic programme fails its own guarded bar in every
compartment. **The nerve is not the binding constraint on this sweep; the systemic floor
is.**

Source credit: PMID 38331886 (Hu et al., Fluids Barriers CNS 21(1):13, 2024). Reports 225,
226, 227, 228 and 229 of this repository.

Assumptions and limits are enumerated in :func:`what_the_sufficiency_does_not_establish`.
"""

from __future__ import annotations

from canine_onc.escape.cns_kinetics import required_penetration
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_a_protein_tracer_is_not_a_solute import (
    RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE,
)
from canine_onc.escape.l6_site_resolution import binding_subcompartment
from canine_onc.escape.l6_the_intracellular_step_is_owned_for_the_wrong_cell import (
    PACLITAXEL_KPUU_CELL_BRAIN,
    PACLITAXEL_KPUU_CELL_SN,
    VINCRISTINE_KPUU_CELL_SN,
)
from canine_onc.escape.lymphoma_closure_program import (
    BACKBONE_KILL_SWEEP,
    LYMPHOMA_BAR_PER_DAY,
    program_closure_summary,
)
from canine_onc.escape.robustness import sweep

__all__ = [
    "MEASURED_CELL_PARTITION_SPAN",
    "NO_EXPOSURE_RESPONSE_MODEL_IS_FITTED",
    "THE_ARCHITECTURE_REFUSED_THIS_REPORT",
    "THE_INEQUALITY_NEEDS_NO_PARAMETER",
    "decide_access_sufficiency",
    "sweep_the_cell_partition_factor",
    "the_access_sufficiency_claim",
    "the_backbone_floor_leaves_no_penetration_margin",
    "the_binding_constraint_is_not_the_nerve",
    "the_breakeven_partition_factor",
    "the_explanation_is_inverted",
    "the_parameter_free_inequality",
    "what_the_sufficiency_does_not_establish",
    "why_no_hill_model_is_fitted",
]

# PMID 38331886's full measured span of cross-cell-type unbound partition ratios, lowest
# (vincristine, sciatic nerve) to highest (paclitaxel, brain). The lymphoma-cell value is
# not in this set and is not owned anywhere; this span is what the sweep runs over, so the
# cell-type-class transfer report 229 named is PROPAGATED rather than committed.
MEASURED_CELL_PARTITION_SPAN: tuple[float, float] = (
    VINCRISTINE_KPUU_CELL_SN,
    PACLITAXEL_KPUU_CELL_BRAIN,
)

THE_INEQUALITY_NEEDS_NO_PARAMETER: str = (
    "For any exposure-response monotone non-decreasing in concentration -- Hill at any "
    "cooperativity and any EC50 included -- a compartment whose unbound target-site "
    "concentration is at or above the reference compartment's delivers at or above the "
    "reference rate. So phi_nerve >= 1 implies k_nerve >= k_systemic with NO fitted "
    "parameter. The canine lymphoma taxane potency, the lymphoma-cell partition ratio and "
    "the canine free fraction are all unowned and NONE of them is needed to sign this"
)

NO_EXPOSURE_RESPONSE_MODEL_IS_FITTED: str = (
    "Not one of ARM_TABLE's seven arms is priced from an IC50 through a pharmacodynamic "
    "model: they are class allocations, measured depletion rates and bracketed transfers. "
    "l10_cb839_canine_potency.an_ic50_is_not_a_flux_suppression_fraction calls reading a "
    "potency as a rate 'a units error dressed as evidence'. A Hill-derived rate would not "
    "be commensurable with the 0.099/day bar, which is itself a measured depletion rate. "
    "So this report fits nothing and signs an inequality instead"
)

THE_ARCHITECTURE_REFUSED_THIS_REPORT: str = (
    "binding_stratum_served reads SubCompartment.is_served_under_the_bar (report 243; it read "
    "is_served until then) -- the CLEARANCE booleans, each conjoined with its typed grade. "
    "Report 225 rewired it there after verifying that correcting one DELIVERY boolean "
    "would flip the conjunct to met, L6 to CLOSED and the programme to DURABLE, which "
    "would have manufactured a durability verdict invariant 7 forbids. Everything this "
    "report establishes is about delivery and exposure, so the conjunct is wired so that "
    "exactly this class of finding cannot move it. That wiring is CORRECT: access being "
    "sufficient is not evidence the compartment was cleared. The refusal is recorded, not "
    "worked around"
)


def why_no_hill_model_is_fitted() -> dict[str, object]:
    """The method decision, grounded in the package's own pricing convention."""
    return {
        "statement": NO_EXPOSURE_RESPONSE_MODEL_IS_FITTED,
        "arm_table_pricing_bases": (
            "class allocation",
            "measured depletion rate",
            "bracketed transfer",
        ),
        "arms_priced_from_an_ic50_via_a_pd_model": 0,
        "the_existing_refusal": (
            "l10_cb839_canine_potency.an_ic50_is_not_a_flux_suppression_fraction"
        ),
        "what_is_done_instead": "a parameter-free monotonicity inequality",
        "commensurability": (
            "the 0.099/day bar is a measured normal-B depletion rate (PMID 38662527). A "
            "Hill-derived rate would be a different kind of object and comparing them "
            "would be the units error the existing refusal names"
        ),
        "model_fitted": False,
    }


def the_parameter_free_inequality() -> dict[str, object]:
    """k_nerve >= k_systemic whenever phi_nerve >= 1, for any monotone response."""
    return {
        "statement": THE_INEQUALITY_NEEDS_NO_PARAMETER,
        "the_assumption": "the exposure-response is monotone non-decreasing in concentration",
        "is_that_assumption_restrictive": False,
        "why_not": (
            "every pharmacodynamic model in use satisfies it -- linear, Emax, Hill at any "
            "cooperativity, threshold. It is weaker than linearity, which is what "
            "required_penetration assumes, and it is the only assumption here"
        ),
        "quantities_it_removes_from_the_argument": (
            "canine lymphoma taxane potency (unowned)",
            "lymphoma-cell unbound partition ratio (unowned, report 229)",
            "canine taxane plasma free fraction (unowned)",
        ),
        "quantities_it_still_needs": ("phi_nerve >= 1",),
        "why_required_penetration_is_not_used_to_scale": (
            "required_penetration assumes the kill scales LINEARLY with phi. For phi < 1 "
            "that is conservative, which is the regime it was written for. For phi > 1 the "
            "same linearity OVERSTATES the kill, so using it on a surplus would apply a "
            "conservative tool outside the regime in which it is conservative"
        ),
    }


def the_breakeven_partition_factor() -> dict[str, object]:
    """How far the unowned factor would have to fall before the inequality flips."""
    breakeven = 1.0 / RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE
    lowest_measured = MEASURED_CELL_PARTITION_SPAN[0]
    return {
        "breakeven": breakeven,
        "lowest_measured_across_any_drug_and_tissue": lowest_measured,
        "margin_below_the_lowest_measured_value": lowest_measured / breakeven,
        "the_schwann_cell_value": PACLITAXEL_KPUU_CELL_SN,
        "margin_below_the_schwann_cell_value": PACLITAXEL_KPUU_CELL_SN / breakeven,
        "reading": (
            "the unowned lymphoma-cell partition factor would have to be 1.8-fold below the "
            "LOWEST value the source measured for any drug in any tissue before the nerve "
            "stopped being at least as well served as the reference compartment"
        ),
        "is_the_access_claim_marginal": False,
    }


def sweep_the_cell_partition_factor() -> dict[str, object]:
    """Propagate the cell-type-class transfer instead of committing it."""
    lo, hi = MEASURED_CELL_PARTITION_SPAN
    result = sweep(
        "kpuu_cell_lymphoma_in_endoneurium",
        lo,
        hi,
        lambda c: RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE * c >= 1.0,
        n=2000,
        seed=0,
    )
    return {
        "parameter": "kpuu_cell_lymphoma_in_endoneurium",
        "span": MEASURED_CELL_PARTITION_SPAN,
        "span_basis": (
            "every cross-cell-type unbound partition ratio PMID 38331886 measures, lowest "
            "(vincristine, sciatic nerve) to highest (paclitaxel, brain). The lymphoma-cell "
            "value is in no species and is NOT assumed -- it is swept"
        ),
        "verdict": result.verdict,
        "closed_fraction": result.closed_fraction,
        "n_samples": result.n_samples,
        "robustly_closed": result.closed_fraction == 1.0,
        "what_closes_here": (
            "phi_nerve >= 1, i.e. the ACCESS half of the question -- not the conjunct"
        ),
        "the_transfer_is_propagated_not_committed": True,
    }


def the_backbone_floor_leaves_no_penetration_margin() -> dict[str, object]:
    """An owned identity: required penetration is exactly 1.0 at the backbone floor."""
    floor, top = BACKBONE_KILL_SWEEP
    at_floor = required_penetration(floor)
    at_top = required_penetration(top)
    return {
        "backbone_sweep": BACKBONE_KILL_SWEEP,
        "unguarded_bar": LYMPHOMA_BAR_PER_DAY,
        "guarded_bar": LYMPHOMA_BAR_PER_DAY * 1.10,
        "required_penetration_at_floor": at_floor,
        "required_penetration_at_top": at_top,
        "the_identity": (
            "the backbone sweep's floor EQUALS the unguarded bar -- both are 0.090/day -- so "
            "required penetration at the floor is exactly 1.0. A sanctuary must be perfectly "
            "permeable merely to meet the UNGUARDED bar there, and no penetration whatever "
            "suffices to meet the guarded one"
        ),
        "no_penetration_suffices_at_the_floor_against_the_guarded_bar": at_floor >= 1.0,
        "at_the_top_a_third_suffices": at_top,
        # Found while pinning this: required_penetration defaults to the UNGUARDED bar
        # (cns_kinetics._BAR = 0.090) while guard_consistency_audit lists L6 among the routes
        # that apply the 10% guard. The two helpers therefore price this route against
        # different thresholds, and nothing in the package compares them. The arithmetic here
        # is reported against both rather than silently picking one.
        "required_penetration_uses_the_unguarded_bar": True,
        "the_two_thresholds_differ": (
            "required_penetration defaults to cns_kinetics._BAR = 0.090/day, the UNGUARDED "
            "bar, while this route is listed by guard_consistency_audit as applying the 10% "
            "margin guard, i.e. 0.099/day. Against the guarded bar the required penetration "
            "at the backbone floor is 1.1, so NO penetration suffices. Both are reported; "
            "neither is silently preferred"
        ),
        "required_penetration_at_floor_against_the_guarded_bar": (
            required_penetration(floor, LYMPHOMA_BAR_PER_DAY * 1.10)
        ),
    }


def the_binding_constraint_is_not_the_nerve() -> dict[str, object]:
    """Over the backbone sweep, the nerve fails only where every compartment fails."""
    floor, top = BACKBONE_KILL_SWEEP
    guarded = LYMPHOMA_BAR_PER_DAY * 1.10
    result = sweep(
        "backbone_systemic_kill_per_day",
        floor,
        top,
        lambda k: k >= guarded,
        n=2000,
        seed=0,
    )
    return {
        "parameter": "backbone_systemic_kill_per_day",
        "span": BACKBONE_KILL_SWEEP,
        "guarded_bar": guarded,
        "verdict": result.verdict,
        "closed_fraction": result.closed_fraction,
        "n_samples": result.n_samples,
        "reading": (
            "under the parameter-free inequality the nerve delivers at least the systemic "
            "rate, so it clears the guarded bar wherever the systemic rate does. It fails on "
            "the lowest part of the sweep -- and that is exactly where the systemic "
            "programme fails its own guarded bar in EVERY compartment"
        ),
        "the_nerve_is_the_binding_constraint": False,
        "what_is": "the systemic floor, which is not an L6 quantity",
        "why_this_is_not_a_closure": (
            "a PARAMETER_SENSITIVE sweep is not ROBUSTLY_CLOSED, and more importantly this "
            "sweep is about delivered rate while the conjunct asks about clearance"
        ),
    }


def the_explanation_is_inverted() -> dict[str, object]:
    """Weight moves off the sanctuary branch of report 228's three-way, onto the other two."""
    return {
        "the_sanctuary_reading_requires": "that the arm does not get to the compartment",
        "what_the_sweep_shows": (
            "it gets there with a surplus, robustly over every measured partition value"
        ),
        "therefore": (
            "the reason the compartment was not cleared in the one dog given a regimen that "
            "looked adequate (PMID 24419974) is more likely pharmacodynamic or "
            "niche-mediated than geometric"
        ),
        "report_228s_three_way": (
            "a true sanctuary",
            "an inadequate regimen",
            "an L5 or L8 route in a particular anatomy",
        ),
        "weight_moves_off": "a true sanctuary",
        "weight_moves_onto": ("an inadequate regimen", "an L5 or L8 route in a particular anatomy"),
        "is_the_three_way_resolved": False,
        "why_relocating_would_not_close_it_either": (
            "L5 and L8 are closed WITH SCOPE, and whether either scope reaches the "
            "endoneurium is report 229's open roadmap item. Moving an unresolved stratum "
            "into a route whose closure may not cover it relocates an open problem rather "
            "than closing one"
        ),
        "this_is_evidence_not_proof": (
            "it is an argument from an owned exposure quantity rather than from an absence, "
            "which is a better argument than report 228 could make, and it is still an "
            "argument about which explanation is likelier and not a demonstration"
        ),
    }


def the_access_sufficiency_claim() -> Claim:
    """The claim this report adds. Scoped to ACCESS, which is not the conjunct."""
    return Claim(
        name="l6_binding_stratum_access_is_robustly_sufficient",
        statement=(
            "Under any monotone exposure-response, the peripheral-nerve stratum receives at "
            "least the reference compartment's unbound target-site exposure, robustly over "
            "every cross-cell-type partition ratio PMID 38331886 measures (breakeven 0.2273, "
            "1.8-fold below the lowest measured value). This closes the ACCESS question and "
            "not the conjunct, which asks about clearance"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 38331886 for both measured factors; the inequality is parameter-free "
                "under monotonicity; the span is swept with canine_onc.escape.robustness.sweep"
            ),
            note=(
                "DERIVED and not MEASURED: the inequality is a model result, though one with "
                "no fitted parameter. The unowned lymphoma-cell factor is PROPAGATED over the "
                "source's own measured span rather than committed to a value"
            ),
            transfer_direction="rat -> dog for the barrier ratio; cell type SWEPT, not transferred",
            scope="stratum",
            scope_fraction=1.0,
            scope_basis="the whole peripheral-nerve sub-compartment, report 226's binding stratum",
            transferred_value=RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE,
            transferred_from="rat sciatic nerve, unbound interstitial-to-plasma ratio",
            stipulated_inputs=("monotone non-decreasing exposure-response",),
        ),
        load_bearing=False,
        tags=("L6", "access", "parameter-free", "does-not-close-the-conjunct"),
    )


def decide_access_sufficiency() -> dict[str, object]:
    """What this report moved. Read the programme summary; never assert it."""
    summary = program_closure_summary()
    cell = sweep_the_cell_partition_factor()
    backbone = the_binding_constraint_is_not_the_nerve()
    binding = binding_subcompartment()
    return {
        "act_performed": (
            "attempted to close binding_stratum_served by simulation over the quantities "
            "report 229 found unowned, using a parameter-free inequality rather than a "
            "fitted exposure-response model"
        ),
        "access_question_verdict": cell["verdict"],
        "access_closed_fraction": cell["closed_fraction"],
        "access_is_robustly_sufficient": cell["robustly_closed"],
        "breakeven_partition_factor": the_breakeven_partition_factor()["breakeven"],
        "backbone_sweep_verdict": backbone["verdict"],
        "backbone_closed_fraction": backbone["closed_fraction"],
        "the_nerve_is_the_binding_constraint": False,
        "conjunct_moved": False,
        "why_the_conjunct_did_not_move": THE_ARCHITECTURE_REFUSED_THIS_REPORT,
        "clearance_booleans_unchanged": (
            binding.cleared_systemically is False and binding.is_served is False
        ),
        "the_attempt_failed": True,
        "what_it_found_instead": (
            "the sanctuary explanation for this stratum is quantitatively disfavoured, on an "
            "owned exposure quantity rather than on an absence"
        ),
        "route_moved": False,
        "l6_status": "PARTIAL" if "L6" in summary["partial"] else "see program_closure_summary",
        "conjuncts_unmet": ("binding_stratum_served",),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "status": (
            "ACCESS TO THE BINDING STRATUM IS ROBUSTLY SUFFICIENT -- PHI >= 1 OVER EVERY "
            "MEASURED PARTITION VALUE, PARAMETER-FREE UNDER MONOTONICITY, BREAKEVEN 1.8-FOLD "
            "BELOW THE LOWEST MEASURED VALUE. THAT DOES NOT CLOSE THE CONJUNCT, WHICH ASKS "
            "ABOUT CLEARANCE AND WAS WIRED TO CLEARANCE AT REPORT 225 PRECISELY SO AN "
            "EXPOSURE FINDING COULD NOT MOVE IT. THE ARCHITECTURE REFUSED THIS REPORT AND "
            "THE REFUSAL IS CORRECT. WHAT THE SWEEP BUYS IS AN INVERTED EXPLANATION: ACCESS "
            "IS NOT WHY THIS COMPARTMENT WENT UNCLEARED, SO THE REFUSAL IS LIKELIER "
            "PHARMACODYNAMIC OR NICHE-MEDIATED THAN GEOMETRIC -- WHICH RELOCATES AN OPEN "
            "PROBLEM AND DOES NOT CLOSE ONE. L6 STAYS PARTIAL, THE PROGRAMME STAYS NOT "
            "DURABLE."
        ),
    }


def what_the_sufficiency_does_not_establish() -> tuple[str, ...]:
    """Honest limits."""
    return (
        (
            "It does not close L6 and does not meet binding_stratum_served. The conjunct "
            "reads clearance booleans by deliberate design and no exposure finding moves them"
        ),
        (
            "It does not show a taxane kills lymphoma cells in the endoneurium at any rate. "
            "The inequality bounds the nerve rate BELOW by the systemic rate; it says nothing "
            "about the absolute value of either, and the systemic rate for a taxane in canine "
            "lymphoma is itself unowned"
        ),
        (
            "It assumes a monotone non-decreasing exposure-response. That is weaker than the "
            "linearity required_penetration already assumes, but it is an assumption, and a "
            "genuinely non-monotone response -- a hormetic or optimal-concentration effect -- "
            "would break the inequality"
        ),
        (
            "It propagates the lymphoma-cell partition factor over a span measured in OTHER "
            "cell types. A lymphoma cell could lie outside that span entirely; the sweep "
            "bounds the transfer, it does not license it"
        ),
        (
            "It does not resolve report 228's three-way. Weight moves off the sanctuary "
            "branch, which is not the same as excluding it, and neither remaining branch is "
            "shown either"
        ),
        (
            "It does not show that L5's or L8's closure scope reaches the endoneurium. If the "
            "stratum relocates there and those scopes do not cover it, an open problem has "
            "moved rather than closed -- report 229's roadmap item, still open"
        ),
        (
            "The 90.16% backbone figure is not a probability of durability. It is the fraction "
            "of a log-uniform sweep over a bracketed systemic rate, and invariant 7 forbids "
            "reporting durability as odds. It is reported as a sensitivity, and the route's "
            "verdict remains the boolean conjunction"
        ),
        (
            "It performs no new measurement and reads no new source. Both factors and the "
            "whole partition span come from one paper, read in full at report 229"
        ),
    )
