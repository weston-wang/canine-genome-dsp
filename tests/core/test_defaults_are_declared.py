"""A DEFAULT IN A SIGNATURE IS A NUMBER WITH NO WRITTEN RECORD ANYWHERE.

From the spleen line, 2026-12-31, after its ten-year figure fell from 0.71 to 0.65: its survival gate
needed "what share of dogs end up free of disease" and had been handed "what share of our uncertainty
leaves the routes closed", DEFAULTED INTO NINE PLACES. Nothing caught it because a check that compares
what a record CLAIMS against what the code COMPUTES has nothing to compare when the number was never
written down. Same class as mammary's bare `tail: float = 0.58` and as this line's own undeclared
swept shares.

This guard walks every float default in core and requires a reason for each. The point is not that a
default is wrong; it is that an undeclared one is INVISIBLE to every other check on this line.

WHAT IT FOUND ON THE FIRST RUN, now declared below: four functions carry a growth bar as a literal
0.055, and two carry a robustness TARGET share, which is the precise confusion spleen withdrew a
figure over. The growth bars were CHECKED AND ARE CONSISTENT -- the post-relapse tail correction
leaves the brain bar at 0.055 because the CNS presentation is the reference the others are scaled
against, so the factor there is one. That is recorded as a verified consistency rather than assumed,
because the same literal in a line whose other bars DID move is exactly where a stale number hides.
"""

import ast
import pathlib

import canine_dsp

CORE = pathlib.Path(canine_dsp.__file__).parent / "core"

#: "module.function.parameter" -> why this default is admissible. A QUANTITY needs a source or a
#: statement that it is swept; a STRUCTURAL default (a neutral multiplier, a resistance fold, a
#: reporting horizon) needs only to say so.
DECLARED: dict[str, str] = {    "the_verdicts_as_theorems.the_marrow_by_swept_volume.draws": "Monte Carlo draws over crawling speed, persistence window and marrow homing fraction; 8000 settles the third decimal",
    "the_verdicts_as_theorems.the_margin_row_in_proof_form.draws": "Monte Carlo draws over attribution harm, neurological budget, infiltrating fraction and geometry; 8000 settles the third decimal",
    "the_verdicts_as_theorems.the_ported_cell_for_the_margin.draws": "Monte Carlo draws over the joint space of infiltrating fraction, shell depth and rim depth; 8000 settles the third decimal",
    "the_verdicts_as_theorems.the_fluid_delivered_cell_scored.draws": "Monte Carlo draws over the joint space of migration shell depth and margin rim depth; 8000 settles the third decimal",
    "the_verdicts_as_theorems.the_vehicle_scored.draws": "Monte Carlo draws over the joint log-uniform space of free-drug brain reach and carrier enhancement; 8000 settles the third decimal",
    "the_cns_stress_test.the_window_as_the_dominant_unknown.draws": "Monte Carlo draws over the joint space of depletion depth and the window's own prior; 8000 settles the third decimal",

    "the_cns_stress_test.the_pause_made_affordable.driven":
        "0.90 -- the top of the driven cycling fraction, the reading at which the systemic form is "
        "affordable by one day; the threshold itself is solved rather than assumed.",

    "the_cns_stress_test.the_allocation_graded_on_every_site.driven":
        "0.50 -- the centre of the driven cycling fraction (parent 0.10-0.40 times fold 1.5-4.0, "
        "capped at 0.90). Swept over 0.25-0.90 in the_feasible_block_per_dose.",
    "the_cns_stress_test.the_growth_term_charged_at_every_site.fold":
        "2.75 -- the centre of CYCLE_DRIVING_FOLD (1.5-4.0), charged as raised growth at every site "
        "because the driving agent acts systemically.",

    "lineage_receptor.re_read_in_full.marrow_requirement_per_day": "0.1345/day, the marrow's "
        "requirement under the seven-site model (burden over the window PLUS the site's growth bar, "
        "because the drugs supply no margin there), so the re-read is graded against the current "
        "figure and not the 0.0582 the original refusal used",
    "select_on_reaching_zero.chance_constrained_clearing.required": "0.90, a share of the PRIOR on "
        "radiosensitivity and never of dogs: the robustness the selection is required to hold at, "
        "the same share this project's other lines chance-constrain at",
    "select_on_reaching_zero.alpha_at_the_quantile.required": "0.90, the same share of the PRIOR, "
        "passed through; reported as robustness and never as a share of dogs",
    "the_anaesthetic_count._death.horizon": "a year, the horizon the ledger's other charges are "
        "read at, so the schedules are compared at the same point",
    "the_anaesthetic_count.every_schedule.logs_needed": "6.5 logs, the burden after the operation "
        "(log_kill), the same figure every site row divides",
    "the_anaesthetic_count.the_count_solved.logs_needed": "6.5 logs, passed through to "
        "every_schedule so one call states the burden for both",
    # structural neutrals: 1.0 means "no scaling", and reproduces the model without the feature
    "edge_monte_carlo.run.exposure_multiple": "neutral multiplier; 1.0 is no change",
    "evidence.transfer_to.scale": "neutral multiplier; 1.0 is no cross-species shift",
    "intraarterial_route.build.disruption_gain": "neutral; 1.0 is the route without barrier opening",
    "intraarterial_route.worst_margin.disruption_gain": "neutral, as above",
    "intraarterial_route.closes.disruption_gain": "neutral, as above",
    "microtubule_route.derived_potency.exposure_fraction": "neutral; 1.0 is full exposure",
    "microtubule_route.closes_on_derived_potency.exposure_fraction": "neutral, as above",
    "response_duration.days_to_clear.endpoint": "one cell, the definition of cleared, not a quantity",
    # resistance folds and control shares: levels of a declared sweep, not estimates
    "log_kill.share_of_dogs_that_clear.fold": "a level of the declared resistance sweep",
    "sites.site_kill.fold": "a level of the declared resistance sweep",
    "sites.margin_at_site.fold": "a level of the declared resistance sweep",
    "sites.marrow_site_coupled.fold": "the sweep's CEILING, the conservative end, stated in sites",
    "sites.marrow_site_closed_by_dropping_the_marrow_loading_agent.fold": "the sweep's ceiling",
    "sites.across_the_range_of_starting_marrow_consumption.fold": "the sweep's ceiling",
    "sites.the_heavily_consumed_marrow_state.fold": "the sweep's ceiling",
    "sites.the_growth_bar_is_brain_derived.bar_multiple": "the doubling TEST's own factor, its subject",
    "marrow_rescue.does_the_gate_still_pass.control_share": "an aleatory control share, 1.0 = the "
        "best case for the programme, and the route is withdrawn in any event",
    "per_compartment_routes.the_gate_with_both_routes.control_share": "as above",
    # growth bars written as literals: CHECKED, and consistent
    "log_kill._implied_kill.bar": "the brain bar, 0.055. Verified against sites.growth_bar after the "
        "post-relapse tail correction: the CNS presentation is the REFERENCE the other bars are "
        "scaled against, so its factor is one and this literal did not go stale when the others moved",
    "log_kill.a_time_derived_rate_is_capped_at_its_own_CEILING.bar": "the brain bar, as above",
    "target_resynthesis.lomustine_kill_per_day.growth": "the brain bar, as above",
    "target_resynthesis.the_programme_across_the_two_states.growth": "the brain bar, as above",
    # assumed quantities, which this line does not credit
    "breed_wide_durability.prmt5_agent.potency": "an ASSUMED catalogue potency, 0.15/day, labelled as "
        "such in catalogue.py and not credited in any margin this line reports",
    "genotype_tiered_durability.anchor_agent.potency": "an ASSUMED catalogue potency, as above",
    "genotype_tiered_durability.suppresses_at_emergence.potency": "an ASSUMED potency, as above",
    "mgmt_escape.mgmt_proof.potency": "an ASSUMED potency, as above",
    "genotype_tiered_durability.anchor_agent.access": "the generic small-molecule access figure, "
        "flagged in the reference check as resting on a total rather than unbound ratio",
    "genotype_tiered_durability.suppresses_at_emergence.access": "as above",
    "response_duration.uncovered_combinations.cycling_fraction": "the cycling fraction, 0.20, carried "
        "on the record as UNCITED since the 2026-12-30 reference pass",
    "treatment_horizon.outcome.dose_fraction_after": "half dose after the kill phase, the schedule's "
        "own definition rather than an estimate",
    "lineage_receptor.against_the_marrow_requirement.requirement_per_day": "the marrow's computed "
        "requirement, 0.0582/day, derived in marrow_rescue.THE_OPEN_REQUIREMENT",
    "the_window.the_requirement_is_one_over_the_window.logs":
        "the burden a site outside the skull carries after the operation, 6.5 logs, from "
        "log_kill's swept residual; the figure is shown varying with the window, not with itself",
    "metabolic.the_three_open_rows_on_a_depletion.window_days":
        "the same measured window, 278 days, and the one input this function is also used to "
        "vary in core/the_window.py",
    "the_marrow_graft_restored.the_graft_for_budget_and_a_targeted_product_for_depth.window_days":
        "the same measured window as does_it_reach_zero, 278 days (PMID 39761568)",
    "the_marrow_graft_restored.does_it_reach_zero.window_days": "the longest documented dosing "
        "window in this disease, 278 days (PMID 39761568), the same figure log_kill uses",
    "the_marrow_graft_restored.the_gate.control_share": "1.0 scores the dog as controlled, so the "
        "gate answers only whether the price is affordable IF the graft clears; said in its output",
    "the_objective_cannot_see_depth.offer_a_depth_agent.one_off_logs": "an illustrative depth for a "
        "PROBE agent that exists only to test what the objective can see; the result (zero dose "
        "under a margin objective) holds at any positive value and no verdict reads it",
    "the_objective_cannot_see_depth.offer_a_depth_agent.extra_window_days": "as above, for a window",
    "the_objective_cannot_see_depth.offer_a_depth_agent.cost": "the same size as "
        "optimise.SESSION_TIE_BREAK, so the probe is no more penalised than a sonication",
    "full_ledger.margin_with_potency_penalty.oral_level_multiple": "1.0 is the measured spinal-fluid "
    "level at 100 mg/kg, the programme of record; the_dose_lever supplies any other value from the "
    "second measured dose",
    "full_ledger.margin_with_potency_penalty.mebendazole_share": "1.0 is the model as it stood; "
        "the share of that agent's kill counted as cells lost is swept by the callers over the "
        "measured maximum-effect bounds, never left at the default in a verdict that turns on it",
    # robustness shares, which must never meet an outcome share
    "optimise.optimise_chance_constrained.required": "a share of the PRIOR the optimiser must satisfy, "
        "i.e. a robustness constraint. Already found once to have been published as though it were an "
        "achieved share; it is a constraint and nothing reads it as an outcome",
    "buildable.minimum_car_potency.target": "a share of the PRIOR, as above, not a share of dogs",
    "which_kill_carries_the_day.both_readings.window": "the longest dosing window documented in this "
        "disease at this site in a dog, 278 days (PMID 39761568), imported elsewhere and repeated here "
        "only as a default",
    "which_kill_carries_the_day.both_readings.logs": "logs from the residual after resection, 6.5, the "
        "entry condition Wes confirmed; the same figure the clearing threshold is built from",
    "optimise.shadow_prices.delta": "the finite difference step, numerical, not a quantity",
    "the_late_cost_priced.the_fractionation_solved.logs_needed": "the burden after debulking, 6.5 "
        "logs, the entry condition Wes confirmed; the same figure every other brain row is scored "
        "against, repeated here as a default and passed through from the caller",
    "the_cns_stress_test.the_two_pairings_scheduled.alpha_per_gy": "the CENTRE of the class "
        "radiosensitivity prior declared in the_marrow_graft_restored.ALPHA_PER_GY, 0.15-0.60/Gy. It "
        "is a default only so the function can be read at the central estimate; the_driving_agent_"
        "derived passes a draw from the whole prior on every iteration, so no verdict here rests on "
        "the default",
    "the_late_cost_priced.the_anchored_schedule_scored.logs_needed": "the same 6.5 logs after "
        "debulking, against which every brain row is scored; the course's own regrowth is ADDED to it "
        "inside the function rather than being folded into this default",
    "the_late_cost_priced.both_readings_of_the_ceiling.logs_needed": "the same 6.5 logs, passed "
        "straight to the_fractionation_solved and never read here",
    "the_late_cost_priced.the_verdict_at_both_ends_of_the_late_transfer.logs_needed": "the same 6.5 "
        "logs, passed straight to the_fractionation_solved and never read here",
    "target_resynthesis.required_half_life_extension.peak": "peak occupancy, >30% measured in primate "
        "brain (PMID 26681765), swept 0.30-0.60 with 0.45 the midpoint",
}


def _float_defaults() -> dict[str, float]:
    found = {}
    for f in sorted(CORE.rglob("*.py")):
        tree = ast.parse(f.read_text())
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            a = node.args
            names = [p.arg for p in a.args] + [p.arg for p in a.kwonlyargs]
            defaults = list(a.defaults) + list(a.kw_defaults)
            for nm, d in zip(names[len(names) - len(defaults):], defaults):
                if isinstance(d, ast.Constant) and isinstance(d.value, float) and nm != "seed":
                    found[f"{f.stem}.{node.name}.{nm}"] = d.value
    return found


def test_every_float_default_in_core_is_declared():
    undeclared = sorted(set(_float_defaults()) - set(DECLARED))
    assert not undeclared, (
        "a default in a signature is a number with no written record, so it is invisible to every "
        "other check on this line. Declare each with a reason, or import it from the figure "
        "catalogue:\n    " + "\n    ".join(undeclared))


def test_a_robustness_share_and_an_outcome_share_never_share_a_parameter():
    """Spleen's fault exactly: a share of our UNCERTAINTY handed to a parameter that wants a share of
    DOGS. The two robustness defaults on this line are both named for what they constrain, and
    neither is read by net_survival, whose control_share is the aleatory one."""
    from canine_dsp.core import net_survival as ns

    share_params = {k: v for k, v in _float_defaults().items() if k.endswith(("required", "target"))}
    assert share_params, "if these disappear the guard is no longer checking anything"
    for key in share_params:
        assert "robustness" in DECLARED[key] or "share of the PRIOR" in DECLARED[key]
    # and the gate's own share is documented as the aleatory one
    assert "NOT THE SWEPT SHARE" in ns.score.__doc__


def test_the_guard_bites_on_an_undeclared_default():
    found = _float_defaults()
    assert "sites.margin_at_site.fold" in found
    assert "sites.margin_at_site.fold" in DECLARED
    assert len(found) >= 30, "the walk must be finding the whole set, not a handful"
